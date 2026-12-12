"""VEZILKA model-gateway client for Amanet.

Standard library only (no `openai` package needed), so `python server.py` keeps
working with zero third-party dependencies and deploys as a plain Python image.

The gateway is an OpenAI-compatible LiteLLM proxy:
    https://litellm.vezilka.ai/v1

Models used here:
    qwen4-*               chat / drafting / translation (one instance per team)
    qwen3-embedding-0.6b  semantic search vectors
    whisper               Macedonian speech-to-text
    dots.mocr             OCR / vision
    omnivoice             text-to-speech narration
    qwen-image            "how it looked in the past" illustrations

Shared infrastructure rule: one request in flight per model.  Every call goes
through `_model_lock(...)` and transient failures are retried with back-off.
"""

from __future__ import annotations

import json
import mimetypes
import os
import re
import socket
import threading
import time
from pathlib import Path
from typing import Any, Iterable
from urllib import request as urlrequest
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse

DEFAULT_BASE_URL = "https://litellm.vezilka.ai/v1"
EMBEDDING_MODEL = "qwen3-embedding-0.6b"
OCR_MODEL = "dots.mocr"
STT_MODEL = "whisper"
TTS_MODEL = "omnivoice"
IMAGE_MODEL = "qwen-image"

RETRY_STATUS = {408, 409, 425, 429, 500, 502, 503, 504}
CHAT_INSTANCE_RE = re.compile(r"^qwen4-\d+$")

# Latitude/longitude envelope of North Macedonia used by the app.
MK_LAT_MIN, MK_LAT_MAX = 40.5, 42.6
MK_LNG_MIN, MK_LNG_MAX = 20.2, 23.2

REGIONS: dict[str, dict[str, Any]] = {
    "skopje": {"name_en": "Skopje", "name_mk": "Скопски", "center": (41.9981, 21.4254)},
    "pelagonia": {"name_en": "Pelagonia", "name_mk": "Пелагониски", "center": (41.15, 21.35)},
    "southwest": {"name_en": "Southwest", "name_mk": "Југозападен", "center": (41.25, 20.75)},
    "polog": {"name_en": "Polog", "name_mk": "Полошки", "center": (41.79, 20.92)},
    "vardar": {"name_en": "Vardar", "name_mk": "Вардарски", "center": (41.55, 21.95)},
    "east": {"name_en": "East", "name_mk": "Источен", "center": (41.78, 22.45)},
    "southeast": {"name_en": "Southeast", "name_mk": "Југоисточен", "center": (41.42, 22.65)},
    "northeast": {"name_en": "Northeast", "name_mk": "Североисточен", "center": (42.13, 22.05)},
}

CATEGORIES = ("fountains", "family", "architecture", "crafts", "audio_oral", "other")

# Well-known villages/cities shown by the frontend (mirrors macedonia-regions.js).
GAZETTEER: list[dict[str, Any]] = [
    {"en": "Skopje (Old Bazaar)", "mk": "Скопје (Стара чаршија)", "region": "skopje", "lat": 42.0014, "lng": 21.4368},
    {"en": "Gorno Nerezi", "mk": "Горно Нерези", "region": "skopje", "lat": 41.9767, "lng": 21.3744},
    {"en": "Matka", "mk": "Матка", "region": "skopje", "lat": 41.9519, "lng": 21.2981},
    {"en": "Kuchevishte", "mk": "Кучевиште", "region": "skopje", "lat": 42.1114, "lng": 21.4192},
    {"en": "Bitola", "mk": "Битола", "region": "pelagonia", "lat": 41.0314, "lng": 21.3347},
    {"en": "Krushevo", "mk": "Крушево", "region": "pelagonia", "lat": 41.3703, "lng": 21.2489},
    {"en": "Prilep", "mk": "Прилеп", "region": "pelagonia", "lat": 41.3451, "lng": 21.5550},
    {"en": "Brajchino", "mk": "Брајчино", "region": "pelagonia", "lat": 40.9056, "lng": 21.1592},
    {"en": "Resen", "mk": "Ресен", "region": "pelagonia", "lat": 41.0894, "lng": 21.0122},
    {"en": "Nizhepole", "mk": "Нижеполе", "region": "pelagonia", "lat": 41.0108, "lng": 21.2464},
    {"en": "Vevchani", "mk": "Вевчани", "region": "southwest", "lat": 41.2406, "lng": 20.5931},
    {"en": "Ohrid", "mk": "Охрид", "region": "southwest", "lat": 41.1172, "lng": 20.8016},
    {"en": "Struga", "mk": "Струга", "region": "southwest", "lat": 41.1778, "lng": 20.6789},
    {"en": "Trpejca", "mk": "Трпејца", "region": "southwest", "lat": 40.9606, "lng": 20.7836},
    {"en": "Radozhda", "mk": "Радожда", "region": "southwest", "lat": 41.1031, "lng": 20.6336},
    {"en": "Belica", "mk": "Белица", "region": "southwest", "lat": 41.4044, "lng": 20.6489},
    {"en": "Galichnik", "mk": "Галичник", "region": "polog", "lat": 41.5928, "lng": 20.6542},
    {"en": "Lazaropole", "mk": "Лазарополе", "region": "polog", "lat": 41.5356, "lng": 20.6956},
    {"en": "Tetovo", "mk": "Тетово", "region": "polog", "lat": 42.0069, "lng": 20.9715},
    {"en": "Gostivar", "mk": "Гостивар", "region": "polog", "lat": 41.8026, "lng": 20.9089},
    {"en": "Janche", "mk": "Јанче", "region": "polog", "lat": 41.5881, "lng": 20.6311},
    {"en": "Veles", "mk": "Велес", "region": "vardar", "lat": 41.7156, "lng": 21.7756},
    {"en": "Kavadarci", "mk": "Кавадарци", "region": "vardar", "lat": 41.4331, "lng": 22.0119},
    {"en": "Negotino", "mk": "Неготино", "region": "vardar", "lat": 41.4844, "lng": 22.0906},
    {"en": "Demir Kapija", "mk": "Демир Капија", "region": "vardar", "lat": 41.4061, "lng": 22.2422},
    {"en": "Bogomila", "mk": "Богомила", "region": "vardar", "lat": 41.5936, "lng": 21.4719},
    {"en": "Berovo", "mk": "Берово", "region": "east", "lat": 41.7031, "lng": 22.8578},
    {"en": "Shtip", "mk": "Штип", "region": "east", "lat": 41.7458, "lng": 22.1958},
    {"en": "Kochani", "mk": "Кочани", "region": "east", "lat": 41.9164, "lng": 22.4128},
    {"en": "Lesnovo", "mk": "Лесново", "region": "east", "lat": 42.0133, "lng": 22.2278},
    {"en": "Pehchevo", "mk": "Пехчево", "region": "east", "lat": 41.7622, "lng": 22.8875},
    {"en": "Koleshino", "mk": "Колешино", "region": "southeast", "lat": 41.3853, "lng": 22.8114},
    {"en": "Strumica", "mk": "Струмица", "region": "southeast", "lat": 41.4378, "lng": 22.6427},
    {"en": "Smolari", "mk": "Смолари", "region": "southeast", "lat": 41.3728, "lng": 22.9056},
    {"en": "Gevgelija", "mk": "Гевгелија", "region": "southeast", "lat": 41.1417, "lng": 22.5014},
    {"en": "Dojran", "mk": "Дојран", "region": "southeast", "lat": 41.1864, "lng": 22.7208},
    {"en": "Kratovo", "mk": "Кратово", "region": "northeast", "lat": 42.0786, "lng": 22.1778},
    {"en": "Kumanovo", "mk": "Куманово", "region": "northeast", "lat": 42.1322, "lng": 21.7144},
    {"en": "Kriva Palanka", "mk": "Крива Паланка", "region": "northeast", "lat": 42.2017, "lng": 22.3317},
    {"en": "Staro Nagorichane", "mk": "Старо Нагоричане", "region": "northeast", "lat": 42.1981, "lng": 21.8286},
]


class AIServiceError(RuntimeError):
    """Raised when the gateway rejects a call or is unreachable."""


def _norm(text: Any) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip()


def _short(text: Any, limit: int) -> str:
    value = _norm(text)
    if len(value) <= limit:
        return value
    cut = value[:limit].rsplit(" ", 1)[0] or value[:limit]
    return cut.rstrip(" ,;:") + "…"


def extract_json(text: str) -> dict[str, Any]:
    """Pull the first JSON object out of a model answer (tolerates code fences)."""
    cleaned = (text or "").strip()
    if not cleaned:
        raise AIServiceError("The model returned an empty answer. Try again.")
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```[a-zA-Z]*\s*", "", cleaned)
        cleaned = re.sub(r"\s*```$", "", cleaned).strip()
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end <= start:
        raise AIServiceError("The model did not return JSON. Try again.")
    try:
        data = json.loads(cleaned[start : end + 1])
    except json.JSONDecodeError as exc:
        raise AIServiceError(f"The model returned malformed JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise AIServiceError("The model did not return a JSON object.")
    return data


def cosine(a: Iterable[float], b: Iterable[float]) -> float:
    va, vb = list(a), list(b)
    if len(va) != len(vb):
        return 0.0
    dot = sum(x * y for x, y in zip(va, vb))
    na = sum(x * x for x in va) ** 0.5
    nb = sum(y * y for y in vb) ** 0.5
    if not na or not nb:
        return 0.0
    return dot / (na * nb)


def _multipart(fields: dict[str, str], files: list[tuple[str, str, str, bytes]]) -> tuple[str, bytes]:
    boundary = "----AmanetAI" + os.urandom(12).hex()
    chunks: list[bytes] = []
    for name, value in fields.items():
        chunks.append(
            (
                f"--{boundary}\r\n"
                f'Content-Disposition: form-data; name="{name}"\r\n\r\n'
                f"{value}\r\n"
            ).encode("utf-8")
        )
    for field, filename, content_type, data in files:
        safe_name = str(filename).replace('"', "_").replace("\r", "_").replace("\n", "_")
        chunks.append(
            (
                f"--{boundary}\r\n"
                f'Content-Disposition: form-data; name="{field}"; filename="{safe_name}"\r\n'
                f"Content-Type: {content_type}\r\n\r\n"
            ).encode("utf-8")
            + data
            + b"\r\n"
        )
    chunks.append(f"--{boundary}--\r\n".encode("utf-8"))
    return f"multipart/form-data; boundary={boundary}", b"".join(chunks)


_IMAGE_MIME_BY_EXT = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".webp": "image/webp",
    ".gif": "image/gif",
    ".svg": "image/svg+xml",
}

_AUDIO_MIME_BY_EXT = {
    ".mp3": "audio/mpeg",
    ".wav": "audio/wav",
    ".ogg": "audio/ogg",
    ".m4a": "audio/mp4",
    ".aac": "audio/aac",
    ".webm": "audio/webm",
    ".flac": "audio/flac",
    ".opus": "audio/opus",
}


def _guess_media_mime(filename: str, overrides: dict[str, str], default: str) -> str:
    ext = Path(filename).suffix.lower()
    if ext in overrides:
        return overrides[ext]
    return mimetypes.guess_type(filename)[0] or default


class AIService:
    """Thread-safe, retrying client for the VEZILKA model gateway."""

    def __init__(
        self,
        base_url: str = DEFAULT_BASE_URL,
        api_key: str = "",
        chat_model: str = "",
        tts_voice: str = "",
        *,
        enabled: bool = True,
        max_retries: int = 2,
        backoff_seconds: float = 3.0,
    ) -> None:
        self.base_url = (base_url or DEFAULT_BASE_URL).rstrip("/")
        self.api_key = (api_key or "").strip()
        self.chat_model = (chat_model or "").strip()
        self.tts_voice = tts_voice or ""
        self.enabled = enabled
        self.max_retries = max(0, int(max_retries))
        self.backoff_seconds = max(0.0, float(backoff_seconds))
        self._locks: dict[str, threading.Lock] = {}
        self._locks_guard = threading.Lock()
        self._models_cache: list[str] | None = None
        self._model_error = ""

    # ------------------------------------------------------------------ setup
    @classmethod
    def from_env(cls) -> "AIService":
        base = (
            os.environ.get("VEZILKA_BASE_URL")
            or os.environ.get("LITELLM_BASE_URL")
            or DEFAULT_BASE_URL
        )
        key = os.environ.get("VEZILKA_API_KEY") or os.environ.get("LITELLM_API_KEY") or ""
        model = os.environ.get("QWEN_MODEL") or os.environ.get("VEZILKA_CHAT_MODEL") or ""
        voice = os.environ.get("VEZILKA_TTS_VOICE", "")
        enabled = os.environ.get("AI_ENABLED", "1").strip().lower() not in {
            "0",
            "false",
            "no",
            "off",
        }
        return cls(base_url=base, api_key=key, chat_model=model, tts_voice=voice, enabled=enabled)

    @staticmethod
    def _looks_like_key(key: str) -> bool:
        placeholder = {"", "sk-...", "sk-xxx", "changeme", "<key>"}
        return key.strip() not in placeholder and len(key.strip()) >= 16 and "..." not in key

    @property
    def available(self) -> bool:
        return bool(self.enabled and self.base_url and self._looks_like_key(self.api_key))

    def status(self) -> dict[str, Any]:
        return {
            "available": self.available,
            "model": self.chat_model or "(auto)",
            "base_url": self.base_url,
            "error": self._model_error if self.available else self._not_configured_reason(),
        }

    def _not_configured_reason(self) -> str:
        if not self.enabled:
            return "AI is disabled (AI_ENABLED=0)."
        if not self._looks_like_key(self.api_key):
            return "Set VEZILKA_API_KEY in .env to enable AI features."
        return ""

    def _require_ready(self) -> None:
        if not self.available:
            raise AIServiceError(self._not_configured_reason() or "AI service is not configured.")

    def _lock_for(self, model: str) -> threading.Lock:
        with self._locks_guard:
            if model not in self._locks:
                self._locks[model] = threading.Lock()
            return self._locks[model]

    # -------------------------------------------------------------- transport
    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "User-Agent": "Amanet/1.0 (+VEZILKA hackathon)",
        }

    def _error_message(self, body: bytes) -> str:
        text = body.decode("utf-8", errors="replace").strip()
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError:
            return text[:400] or "unknown gateway error"
        if isinstance(parsed, dict):
            err = parsed.get("error")
            if isinstance(err, dict) and err.get("message"):
                return str(err["message"])
            if isinstance(err, str):
                return err
            for key in ("detail", "message"):
                if parsed.get(key):
                    return str(parsed[key])
        return text[:400] or "unknown gateway error"

    def _send(self, path: str, data: bytes, content_type: str, *, model: str, timeout: float) -> bytes:
        self._require_ready()
        url = f"{self.base_url}/{path.lstrip('/')}"
        headers = self._headers()
        headers["Content-Type"] = content_type
        headers["Accept"] = "application/json"
        with self._lock_for(model):
            last_error: Exception | None = None
            for attempt in range(self.max_retries + 1):
                try:
                    req = urlrequest.Request(url, data=data, headers=headers, method="POST")
                    with urlrequest.urlopen(req, timeout=timeout) as resp:
                        return resp.read()
                except HTTPError as exc:
                    body = b""
                    try:
                        body = exc.read()
                    except Exception:  # pragma: no cover - defensive
                        pass
                    message = self._error_message(body)
                    last_error = AIServiceError(
                        f"{model} call failed ({exc.code}): {message}"
                    )
                    if exc.code in RETRY_STATUS and attempt < self.max_retries:
                        time.sleep(self.backoff_seconds * (2**attempt))
                        continue
                    raise last_error from exc
                except (URLError, socket.timeout, TimeoutError, ConnectionError) as exc:
                    last_error = AIServiceError(
                        f"Could not reach the VEZILKA gateway ({model}): {exc}"
                    )
                    if attempt < self.max_retries:
                        time.sleep(self.backoff_seconds * (2**attempt))
                        continue
                    raise last_error from exc
        raise last_error or AIServiceError("The VEZILKA gateway call failed.")

    def _post_json(self, path: str, payload: dict[str, Any], *, model: str, timeout: float) -> Any:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        raw = self._send(path, body, "application/json", model=model, timeout=timeout)
        try:
            return json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise AIServiceError(f"{model} returned a non-JSON response.") from exc

    def _get_json(self, path: str, *, timeout: float = 30.0) -> Any:
        self._require_ready()
        url = f"{self.base_url}/{path.lstrip('/')}"
        req = urlrequest.Request(url, headers=self._headers(), method="GET")
        try:
            with urlrequest.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except HTTPError as exc:
            body = b""
            try:
                body = exc.read()
            except Exception:  # pragma: no cover
                pass
            raise AIServiceError(f"Gateway error ({exc.code}): {self._error_message(body)}") from exc
        except (URLError, socket.timeout, TimeoutError, json.JSONDecodeError) as exc:
            raise AIServiceError(f"Could not reach the VEZILKA gateway: {exc}") from exc

    # ------------------------------------------------------------- model list
    def models(self) -> list[str]:
        if self._models_cache is not None:
            return self._models_cache
        try:
            data = self._get_json("/models")
            ids = [str(item.get("id", "")) for item in (data.get("data") or [])]
            ids = [i for i in ids if i]
            self._models_cache = ids
            self._model_error = ""
            return ids
        except AIServiceError as exc:
            self._model_error = str(exc)
            return []

    def resolve_chat_model(self) -> str:
        if self.chat_model:
            return self.chat_model
        ids = self.models()
        candidates = sorted(i for i in ids if CHAT_INSTANCE_RE.match(i))
        if not candidates:
            raise AIServiceError(
                "No qwen4 chat instance is available on the gateway. Set QWEN_MODEL in .env."
            )
        self.chat_model = candidates[0]
        return self.chat_model

    # ------------------------------------------------------------------- chat
    def chat(
        self,
        messages: list[dict[str, Any]],
        *,
        model: str | None = None,
        temperature: float = 0.2,
        max_tokens: int = 4096,
        timeout: float = 180.0,
        disable_thinking: bool = True,
    ) -> str:
        target = model or self.resolve_chat_model()
        payload: dict[str, Any] = {
            "model": target,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if disable_thinking:
            payload["chat_template_kwargs"] = {"enable_thinking": False}
        data = self._post_json("/chat/completions", payload, model=target, timeout=timeout)
        choices = data.get("choices") or []
        if not choices:
            raise AIServiceError("The chat model returned no choices.")
        message = choices[0].get("message") or {}
        content = message.get("content")
        if isinstance(content, list):
            content = " ".join(
                str(part.get("text", "")) for part in content if isinstance(part, dict)
            )
        content = (content or "").strip()
        if not content:
            finish = choices[0].get("finish_reason")
            raise AIServiceError(
                "The chat model returned an empty answer"
                + (f" (finish_reason={finish})" if finish else "")
                + ". Try again."
            )
        return content

    # ------------------------------------------------------------------- ASR
    def transcribe(
        self, file_bytes: bytes, filename: str, *, language: str = "mk", timeout: float = 300.0
    ) -> dict[str, Any]:
        mime = _guess_media_mime(filename, _AUDIO_MIME_BY_EXT, "application/octet-stream")
        fields: dict[str, str] = {"model": STT_MODEL, "response_format": "json"}
        lang = (language or "").strip()
        if lang and lang.lower() != "auto":
            fields["language"] = lang
        content_type, body = _multipart(
            fields,
            [("file", filename, mime, file_bytes)],
        )
        raw = self._send(
            "/audio/transcriptions", body, content_type, model=STT_MODEL, timeout=timeout
        )
        try:
            data = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise AIServiceError("Whisper returned a non-JSON response.") from exc
        text = _norm(data.get("text", ""))
        if not text:
            raise AIServiceError("No speech was detected in the recording.")
        return {"text": text, "language": data.get("language") or lang or "auto"}

    # ------------------------------------------------------------------- OCR
    def ocr(
        self,
        image_bytes: bytes,
        filename: str = "photo.jpg",
        *,
        instruction: str | None = None,
        timeout: float = 240.0,
    ) -> str:
        import base64

        mime = _guess_media_mime(filename, _IMAGE_MIME_BY_EXT, "image/jpeg")
        if not mime.startswith("image/"):
            mime = "image/jpeg"
        data_url = f"data:{mime};base64,{base64.b64encode(image_bytes).decode('ascii')}"
        prompt = instruction or "Extract the text content from this image."
        content = self.chat(
            [
                {
                    "role": "user",
                    "content": [
                        {"type": "image_url", "image_url": {"url": data_url}},
                        {"type": "text", "text": prompt},
                    ],
                },
            ],
            model=OCR_MODEL,
            temperature=0,
            max_tokens=2000,
            timeout=timeout,
            disable_thinking=False,
        )
        return content.strip()

    # ------------------------------------------------------------------- TTS
    def speak(self, text: str, *, voice: str | None = None, timeout: float = 240.0) -> bytes:
        payload = {
            "model": TTS_MODEL,
            "input": text,
            "voice": self.tts_voice if voice is None else voice,
            "response_format": "wav",
        }
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        raw = self._send("/audio/speech", body, "application/json", model=TTS_MODEL, timeout=timeout)
        if len(raw) < 64:
            raise AIServiceError("The speech model returned an empty audio file.")
        return raw

    # --------------------------------------------------------------- images
    def generate_image(
        self, prompt: str, *, size: str = "1024x1024", timeout: float = 420.0
    ) -> tuple[bytes, str]:
        import base64

        payload = {"model": IMAGE_MODEL, "prompt": prompt, "n": 1, "size": size}
        data = self._post_json("/images/generations", payload, model=IMAGE_MODEL, timeout=timeout)
        items = data.get("data") or []
        if not items:
            raise AIServiceError("The image model returned no image.")
        item = items[0]
        if item.get("b64_json"):
            return base64.b64decode(item["b64_json"]), ".png"
        url = item.get("url")
        if not url:
            raise AIServiceError("The image model returned no image data.")
        parsed = urlparse(url)
        ext = Path(parsed.path).suffix or ".png"
        try:
            with urlrequest.urlopen(url, timeout=120) as resp:
                return resp.read(), ext
        except (URLError, HTTPError) as exc:
            raise AIServiceError(f"Could not download the generated image: {exc}") from exc

    # ------------------------------------------------------------ embeddings
    def embed(self, texts: list[str], *, batch_size: int = 32, timeout: float = 180.0) -> list[list[float]]:
        if not texts:
            return []
        vectors: list[list[float]] = []
        for start in range(0, len(texts), batch_size):
            batch = [t if t.strip() else " " for t in texts[start : start + batch_size]]
            payload = {"model": EMBEDDING_MODEL, "input": batch}
            data = self._post_json(
                "/embeddings", payload, model=EMBEDDING_MODEL, timeout=timeout
            )
            items = sorted(data.get("data") or [], key=lambda d: d.get("index", 0))
            if len(items) != len(batch):
                raise AIServiceError("The embedding model returned an unexpected vector count.")
            vectors.extend([list(item.get("embedding") or []) for item in items])
        return vectors

    # ------------------------------------------------------------- drafting
    def draft_entry(self, source_text: str, *, hint: str = "") -> dict[str, Any]:
        """Turn a transcript / OCR text / free story into bilingual entry fields."""
        text = _norm(source_text)
        if not text:
            raise AIServiceError("Add a story, a recording, or a photo first.")
        if len(text) > 24000:
            text = text[:24000]

        regions_line = ", ".join(f"{rid} ({meta['name_en']})" for rid, meta in REGIONS.items())
        villages = "; ".join(f"{g['en']}={g['mk']}" for g in GAZETTEER)
        system = (
            "You are the AI cataloguer of Amanet, a Macedonian cultural-heritage archive. "
            "You turn raw oral-history transcripts, OCR text and notes into clean, factual, "
            "bilingual (English + Macedonian) heritage entries.\n"
            "Return ONLY one JSON object, no markdown, no commentary, with exactly these keys:\n"
            '{"title": "", "title_mk": "", "village": "", "village_mk": "", "region": "", '
            '"lat": 0, "lng": 0, "era": "", "era_mk": "", "category": "", '
            '"description": "", "description_mk": "", "past_note": "", "past_note_mk": "", '
            '"media_caption": "", "media_caption_mk": "", "confidence": "medium"}\n'
            "Rules:\n"
            "- Both languages are mandatory. Macedonian must be natural Macedonian Cyrillic; "
            "do not transliterate.\n"
            "- title: at most 12 words, evocative but factual. title_mk: the Macedonian title.\n"
            "- description: 2-4 sentences (max 700 characters), faithful to the source, no inventions. "
            "description_mk is its Macedonian equivalent, rewritten naturally, not word-for-word.\n"
            "- past_note: only if the source says how the place/family looked or what changed before; "
            "otherwise use an empty string. Same for past_note_mk.\n"
            f"- category must be exactly one of: {', '.join(CATEGORIES)}.\n"
            f"- region must be exactly one of these ids: {regions_line}.\n"
            f"- village/village_mk: the closest known place if it can be identified. Known pairs: {villages}.\n"
            "- lat/lng: decimal coordinates inside North Macedonia if the place is identified, "
            "otherwise null. Never invent coordinates for unknown villages.\n"
            "- era: short label such as '1920s' or 'c. 1895'; era_mk its Macedonian form ('1920-ти'). "
            "If unknown, use an empty string.\n"
            "- media_caption: one short caption for the attached photo/recording; media_caption_mk likewise.\n"
            "- confidence: 'high', 'medium' or 'low' based on how much the source supports the draft.\n"
            "Preserve personal names exactly as written in the source."
        )
        user = f"Raw heritage material:\n\n{text}"
        if hint.strip():
            user += f"\n\nExtra guidance from the contributor: {hint.strip()[:1000]}"

        answer = self.chat(
            [{"role": "system", "content": system}, {"role": "user", "content": user}],
            temperature=0.2,
            max_tokens=6000,
        )
        try:
            raw = extract_json(answer)
        except AIServiceError:
            answer = self.chat(
                [
                    {"role": "system", "content": system},
                    {
                        "role": "user",
                        "content": user
                        + "\n\nYour previous answer was not valid JSON. Return only the JSON object.",
                    },
                ],
                temperature=0,
                max_tokens=6000,
            )
            raw = extract_json(answer)
        return self._normalize_draft(raw)

    def _normalize_draft(self, raw: dict[str, Any]) -> dict[str, Any]:
        def s(key: str, limit: int) -> str:
            return _short(raw.get(key, ""), limit)

        title = s("title", 160)
        title_mk = s("title_mk", 160)
        if not title:
            title = title_mk
        if not title_mk:
            title_mk = title
        description = s("description", 1600)
        description_mk = s("description_mk", 1600)
        if not description:
            description = description_mk
        if not description_mk:
            description_mk = description
        if not title:
            title = title_mk = "Untitled heritage memory"
        if not description:
            description = description_mk = ""

        village = s("village", 120)
        village_mk = s("village_mk", 120)

        region = str(raw.get("region", "") or "").strip().lower()
        if region not in REGIONS:
            region = ""
            match = self._gazetteer_match(village, village_mk)
            if match:
                region = match["region"]

        lat: float | None = None
        lng: float | None = None
        try:
            lat_val = raw.get("lat")
            lng_val = raw.get("lng")
            if lat_val is not None and lng_val is not None:
                lat = float(lat_val)
                lng = float(lng_val)
        except (TypeError, ValueError):
            lat = lng = None
        if not (lat is not None and lng is not None and MK_LAT_MIN <= lat <= MK_LAT_MAX and MK_LNG_MIN <= lng <= MK_LNG_MAX):
            match = self._gazetteer_match(village, village_mk)
            if match:
                lat, lng = match["lat"], match["lng"]
                if not region:
                    region = match["region"]
                if not village:
                    village = match["en"]
                if not village_mk:
                    village_mk = match["mk"]
            else:
                lat = lng = None
        elif not region:
            region = self._nearest_region(lat, lng)

        category = str(raw.get("category", "") or "").strip().lower()
        if category not in CATEGORIES:
            category = "other"

        confidence = str(raw.get("confidence", "medium") or "medium").strip().lower()
        if confidence not in {"high", "medium", "low"}:
            confidence = "medium"

        return {
            "title": title,
            "title_mk": title_mk,
            "village": village,
            "village_mk": village_mk,
            "region": region,
            "lat": round(lat, 4) if lat is not None else None,
            "lng": round(lng, 4) if lng is not None else None,
            "era": s("era", 60),
            "era_mk": s("era_mk", 60),
            "category": category,
            "description": description,
            "description_mk": description_mk,
            "past_note": s("past_note", 1000),
            "past_note_mk": s("past_note_mk", 1000),
            "media_caption": s("media_caption", 200),
            "media_caption_mk": s("media_caption_mk", 200),
            "confidence": confidence,
        }

    def _gazetteer_match(self, village: str, village_mk: str) -> dict[str, Any] | None:
        needles = {v.casefold().strip() for v in (village, village_mk) if v and v.strip()}
        if not needles:
            return None
        for item in GAZETTEER:
            names = {item["en"].casefold(), item["mk"].casefold()}
            if needles & names:
                return item
        # Loose containment match ("Old Bazaar, Skopje" ~ "Skopje").
        for item in GAZETTEER:
            for needle in needles:
                if item["en"].casefold() in needle or item["mk"].casefold() in needle:
                    return item
        return None

    def _nearest_region(self, lat: float, lng: float) -> str:
        best, best_d = "skopje", float("inf")
        for rid, meta in REGIONS.items():
            d_lat = meta["center"][0] - lat
            d_lng = meta["center"][1] - lng
            d = d_lat * d_lat + d_lng * d_lng
            if d < best_d:
                best, best_d = rid, d
        return best

    def enrich_entry(self, entry: dict[str, Any]) -> dict[str, Any]:
        """Fill missing English/Macedonian counterparts of existing entry text."""
        fields = ("title", "village", "era", "description", "past_note")
        payload = {f: str(entry.get(f, "") or "") for f in fields}
        payload.update({f"{f}_mk": str(entry.get(f"{f}_mk", "") or "") for f in fields})

        system = (
            "You are a bilingual cataloguer for a Macedonian cultural-heritage archive. "
            "You receive an entry whose English and Macedonian fields may be incomplete. "
            "Return the same keys as one JSON object, filling every empty field with a faithful "
            "translation or natural equivalent of the other language. Never change a non-empty "
            "field. Keep proper names and place names as given (Macedonian names in Cyrillic). "
            "Return ONLY the JSON object.\n"
            f"Keys: {', '.join(list(payload.keys()))}."
        )
        answer = self.chat(
            [
                {"role": "system", "content": system},
                {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
            ],
            temperature=0.1,
            max_tokens=4000,
        )
        try:
            filled = extract_json(answer)
        except AIServiceError:
            filled = {}
        result: dict[str, Any] = {}
        for key, current in payload.items():
            candidate = _norm(filled.get(key, ""))
            if current:
                result[key] = current
            elif candidate:
                result[key] = _short(candidate, 1600 if "description" in key else 300)
        return result


# --------------------------------------------------------------- helpers
def narration_script(entry: dict[str, Any], lang: str = "mk") -> str:
    """Build the museum-guide narration text for an entry."""
    mk = lang == "mk"

    def pick(field: str) -> str:
        preferred = entry.get(f"{field}_mk") if mk else entry.get(field)
        fallback = entry.get(field) if mk else entry.get(f"{field}_mk")
        return _norm(preferred or fallback or "")

    title = pick("title")
    village = pick("village")
    era = pick("era")
    description = pick("description")
    past_note = pick("past_note")

    parts: list[str] = []
    header = title
    if village:
        header += (f", {village}" if header else village)
    if era:
        header += f" — {era}"
    if header:
        parts.append(header + ".")
    if description:
        parts.append(description)
    if past_note:
        parts.append(past_note)
    text = "\n\n".join(parts).strip()
    if not text:
        text = "Оваа приказна сè уште нема опис." if mk else "This story has no description yet."
    return text[:2400]


def reconstruction_prompt(entry: dict[str, Any]) -> str:
    title = _norm(entry.get("title") or entry.get("title_mk"))
    description = _norm(entry.get("description") or entry.get("description_mk"))
    past_note = _norm(entry.get("past_note") or entry.get("past_note_mk"))
    village = _norm(entry.get("village") or entry.get("village_mk"))
    era = _norm(entry.get("era") or entry.get("era_mk"))
    location = ", ".join(part for part in (village, era) if part)
    core = " ".join(part for part in (title, description, past_note) if part)
    prompt = (
        "Historical reconstruction illustration for a Macedonian cultural heritage archive. "
        + (f"Place and period: {location}. " if location else "")
        + core[:900]
        + " Style: warm sepia and muted earth tones, painterly archival illustration, "
        "authentic period clothing and architecture, soft natural light, no text, "
        "no lettering, no watermark, no modern objects."
    )
    return prompt[:1400]


def mime_for_upload(filename: str) -> str:
    return mimetypes.guess_type(filename)[0] or "application/octet-stream"
