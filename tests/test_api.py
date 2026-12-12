"""Integration tests for Amanet prototype HTTP API and SQLite storage."""

from __future__ import annotations

import json
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from server import create_server


def build_multipart_payload(
    fields: dict[str, str], files: list[tuple[str, str, str, bytes]]
) -> tuple[str, bytes]:
    boundary = "----AmanetTestBoundary7f8a9b"
    chunks: list[bytes] = []
    for name, value in fields.items():
        chunks.append(
            (
                f"--{boundary}\r\n"
                f'Content-Disposition: form-data; name="{name}"\r\n\r\n'
                f"{value}\r\n"
            ).encode("utf-8")
        )
    for field_name, filename, content_type, data in files:
        chunks.append(
            (
                f"--{boundary}\r\n"
                f'Content-Disposition: form-data; name="{field_name}"; filename="{filename}"\r\n'
                f"Content-Type: {content_type}\r\n\r\n"
            ).encode("utf-8")
            + data
            + b"\r\n"
        )
    chunks.append(f"--{boundary}--\r\n".encode("utf-8"))
    return f"multipart/form-data; boundary={boundary}", b"".join(chunks)


class AmanetApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        tmp_path = Path(self.tmp_dir.name)
        self.db_path = tmp_path / "test_amanet.db"
        self.uploads_dir = tmp_path / "uploads"
        self.server = create_server(
            host="127.0.0.1",
            port=0,
            db_path=self.db_path,
            uploads_dir=self.uploads_dir,
            seed=True,
        )
        self.port = self.server.server_address[1]
        self.base_url = f"http://127.0.0.1:{self.port}"
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.tmp_dir.cleanup()

    def _get_json(self, path: str) -> tuple[int, dict]:
        with urlopen(f"{self.base_url}{path}") as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))

    def test_seeded_entries_and_filters(self) -> None:
        status, stats = self._get_json("/api/stats")
        self.assertEqual(status, 200)
        self.assertEqual(stats["counts"]["approved"], 6)
        self.assertEqual(stats["counts"]["pending"], 2)

        _, approved = self._get_json("/api/entries?status=approved")
        self.assertEqual(len(approved["entries"]), 6)

        _, fountains = self._get_json("/api/entries?status=approved&category=fountains")
        self.assertEqual(len(fountains["entries"]), 1)
        self.assertEqual(fountains["entries"][0]["village"], "Vevchani")

        _, search = self._get_json("/api/entries?status=approved&q=Kratovo")
        self.assertEqual(len(search["entries"]), 1)
        self.assertEqual(search["entries"][0]["region"], "northeast")

        from urllib.parse import quote

        _, mk_search = self._get_json(f"/api/entries?status=approved&q={quote('Вевчани')}")
        self.assertEqual(len(mk_search["entries"]), 1)
        self.assertEqual(mk_search["entries"][0]["village_mk"], "Вевчани")
        self.assertTrue(mk_search["entries"][0]["title_mk"])
        self.assertTrue(mk_search["entries"][0]["description_mk"])
        self.assertTrue(mk_search["entries"][0]["media"][0]["caption_mk"])

    def test_multipart_upload_and_moderation_flow(self) -> None:
        fake_svg = b'<svg xmlns="http://www.w3.org/2000/svg"><circle cx="5" cy="5" r="4"/></svg>'
        ctype, body = build_multipart_payload(
            fields={
                "title": "Lazaropole Old Well",
                "village": "Lazaropole",
                "region": "polog",
                "lat": "41.5356",
                "lng": "20.6956",
                "era": "1930s",
                "category": "fountains",
                "description": "Stone spring where shepherds gathered before summer grazing.",
                "past_note": "Original wooden roof burned in 1944 and was rebuilt in stone.",
                "contributor_name": "Ana",
            },
            files=[("files", "lazaropole-well.svg", "image/svg+xml", fake_svg)],
        )
        req = Request(
            f"{self.base_url}/api/entries",
            data=body,
            headers={"Content-Type": ctype},
            method="POST",
        )
        with urlopen(req) as resp:
            self.assertEqual(resp.status, 201)
            created = json.loads(resp.read().decode("utf-8"))["entry"]

        self.assertEqual(created["status"], "pending")
        self.assertEqual(len(created["media"]), 1)
        media_url = created["media"][0]["url"]

        # Uploaded file is served directly
        with urlopen(f"{self.base_url}{media_url}") as media_resp:
            self.assertEqual(media_resp.status, 200)
            self.assertEqual(media_resp.read(), fake_svg)

        # Not yet on public approved feed
        _, public_before = self._get_json("/api/entries?status=approved&q=Lazaropole")
        self.assertEqual(len(public_before["entries"]), 0)

        # Moderate -> approve
        mod_req = Request(
            f"{self.base_url}/api/entries/{created['id']}/moderate",
            data=json.dumps({"action": "approve", "moderator_note": "Verified"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(mod_req) as mod_resp:
            self.assertEqual(mod_resp.status, 200)
            approved = json.loads(mod_resp.read().decode("utf-8"))["entry"]
        self.assertEqual(approved["status"], "approved")

        # Now visible on public approved feed
        _, public_after = self._get_json("/api/entries?status=approved&q=Lazaropole")
        self.assertEqual(len(public_after["entries"]), 1)

    def test_binary_jpeg_upload_preserves_exact_bytes(self) -> None:
        import os

        jpeg_bytes = (
            b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\r\n\n\r\x00"
            + os.urandom(800_000)
            + b"\xff\xd9"
        )
        ctype, body = build_multipart_payload(
            fields={
                "title": "Блатец стара чешма",
                "village": "Блатец",
                "region": "east",
                "lat": "41.8367",
                "lng": "22.5789",
                "era": "1930-ти",
                "category": "fountains",
                "description": "Слика од селото во далечната година",
                "contributor_name": "Андреј",
            },
            files=[("files", "blatec1.jpg", "image/jpeg", jpeg_bytes)],
        )
        req = Request(
            f"{self.base_url}/api/entries",
            data=body,
            headers={"Content-Type": ctype},
            method="POST",
        )
        with urlopen(req) as resp:
            self.assertEqual(resp.status, 201)
            created = json.loads(resp.read().decode("utf-8"))["entry"]

        media_url = created["media"][0]["url"]
        with urlopen(f"{self.base_url}{media_url}") as media_resp:
            self.assertEqual(media_resp.status, 200)
            self.assertEqual(media_resp.read(), jpeg_bytes)

    def test_add_info_to_existing_pin_and_moderate(self) -> None:
        _, entries_resp = self._get_json("/api/entries?status=approved")
        target_pin = entries_resp["entries"][0]
        entry_id = target_pin["id"]

        _, stats_before = self._get_json("/api/stats")
        pending_before = stats_before["counts"]["pending"]

        photo = b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\xff\xd9"
        ctype, body = build_multipart_payload(
            fields={
                "contributor_name": "Марија Стојановска",
                "era": "1955",
                "note": "Мојот дедо раскажуваше дека овде се собирале за Водици.",
                "past_note": "Имало и стара дрвена клупа покрај чешмата.",
            },
            files=[("files", "vodici1955.jpg", "image/jpeg", photo)],
        )
        req = Request(
            f"{self.base_url}/api/entries/{entry_id}/additions",
            data=body,
            headers={"Content-Type": ctype},
            method="POST",
        )
        with urlopen(req) as resp:
            self.assertEqual(resp.status, 201)
            created_add = json.loads(resp.read().decode("utf-8"))["addition"]

        self.assertEqual(created_add["status"], "pending")
        self.assertEqual(len(created_add["media"]), 1)

        _, stats_mid = self._get_json("/api/stats")
        self.assertEqual(stats_mid["counts"]["pending"], pending_before + 1)

        _, pin_before = self._get_json(f"/api/entries/{entry_id}")
        self.assertEqual(len(pin_before["entry"]["additions"]), 0)

        mod_req = Request(
            f"{self.base_url}/api/additions/{created_add['id']}/moderate",
            data=json.dumps({"action": "approve", "moderator_note": "Verified"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(mod_req) as mod_resp:
            self.assertEqual(mod_resp.status, 200)
            approved_add = json.loads(mod_resp.read().decode("utf-8"))["addition"]
        self.assertEqual(approved_add["status"], "approved")

        _, pin_after = self._get_json(f"/api/entries/{entry_id}")
        self.assertEqual(len(pin_after["entry"]["additions"]), 1)
        self.assertEqual(pin_after["entry"]["additions"][0]["contributor_name"], "Марија Стојановска")
        self.assertEqual(len(pin_after["entry"]["additions"][0]["media"]), 1)

    def test_rejects_coordinates_outside_macedonia(self) -> None:
        bad_req = Request(
            f"{self.base_url}/api/entries",
            data=json.dumps(
                {
                    "title": "Invalid Pin",
                    "village": "Nowhere",
                    "region": "skopje",
                    "lat": 48.8566,
                    "lng": 2.3522,
                    "description": "Outside Macedonia bounds.",
                }
            ).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with self.assertRaises(HTTPError) as ctx:
            urlopen(bad_req)
        self.assertEqual(ctx.exception.code, 400)
        ctx.exception.close()


class FakeAIService:
    """Deterministic stand-in for the VEZILKA gateway in tests."""

    available = True

    def __init__(self) -> None:
        self.calls: list[tuple[str, str]] = []

    def status(self) -> dict:
        return {
            "available": True,
            "model": "fake-ai",
            "embedding_model": "fake-embed",
            "base_url": "http://fake",
            "error": "",
        }

    def transcribe(self, payload: bytes, filename: str, language: str = "mk") -> dict:
        self.calls.append(("transcribe", filename))
        return {"text": f"Transcript of {filename} ({language})", "language": language}

    def ocr(self, payload: bytes, filename: str, instruction: str | None = None) -> str:
        self.calls.append(("ocr", filename))
        return f"Handwritten text found in {filename}"

    def embed(self, texts: list[str], **_: object) -> list[list[float]]:
        self.calls.append(("embed", str(len(texts))))
        return [[1.0, 0.0, 0.0] for _ in texts]

    def draft_entry(self, source_text: str, *, hint: str = "") -> dict:
        self.calls.append(("draft", source_text[:20]))
        return {
            "title": "AI title",
            "title_mk": "AI наслов",
            "village": "Trpejca",
            "village_mk": "Трпејца",
            "region": "southwest",
            "lat": 40.9606,
            "lng": 20.7836,
            "era": "1950s",
            "era_mk": "1950-ти",
            "category": "oral_history",
            "description": "An English description.",
            "description_mk": "Македонски опис.",
            "past_note": "",
            "past_note_mk": "",
        }

    def enrich_entry(self, entry: dict) -> dict:
        self.calls.append(("enrich", str(entry.get("id", ""))))
        return {"title": "English title", "description": "English description."}

    def speak(self, text: str, **_: object) -> bytes:
        self.calls.append(("speak", text[:20]))
        return b"RIFF" + b"0" * 64

    def generate_image(self, prompt: str, **_: object) -> tuple[bytes, str]:
        self.calls.append(("image", prompt[:20]))
        return b"\x89PNG\r\n\x1a\n" + b"0" * 32, ".png"


class AmanetAiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        tmp_path = Path(self.tmp_dir.name)
        self.db_path = tmp_path / "test_ai.db"
        self.uploads_dir = tmp_path / "uploads"
        self.ai_cache_dir = tmp_path / "ai-cache"
        self.fake_ai = FakeAIService()
        self.server = create_server(
            host="127.0.0.1",
            port=0,
            db_path=self.db_path,
            uploads_dir=self.uploads_dir,
            static_dir=Path(__file__).resolve().parent.parent / "static",
            ai_cache_dir=self.ai_cache_dir,
            ai_service=self.fake_ai,
            seed=True,
        )
        self.port = self.server.server_address[1]
        self.base_url = f"http://127.0.0.1:{self.port}"
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.tmp_dir.cleanup()

    def _get_json(self, path: str) -> tuple[int, dict]:
        with urlopen(f"{self.base_url}{path}") as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))

    def _post_multipart(self, path: str, fields: dict, files: list) -> dict:
        ctype, body = build_multipart_payload(fields=fields, files=files)
        req = Request(
            f"{self.base_url}{path}",
            data=body,
            headers={"Content-Type": ctype},
            method="POST",
        )
        with urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def test_ai_status_and_draft(self) -> None:
        status, payload = self._get_json("/api/ai/status")
        self.assertEqual(status, 200)
        self.assertTrue(payload["available"])
        self.assertTrue(payload["features"]["transcribe"])
        self.assertTrue(payload["features"]["ocr"])

        req = Request(
            f"{self.base_url}/api/ai/draft",
            data=json.dumps({"text": "Мојот дедо беше рибар во Трпејца."}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(req) as resp:
            draft = json.loads(resp.read().decode("utf-8"))["draft"]
        self.assertEqual(draft["village_mk"], "Трпејца")
        self.assertTrue(draft["title_mk"])

    def test_audio_is_transcribed_and_flagged_image_is_ocrd(self) -> None:
        audio = b"fake-webm-audio-bytes"
        photo_with_text = b"\xff\xd8\xff\xe0JFIF-document\xff\xd9"
        plain_photo = b"\xff\xd8\xff\xe0JFIF-plain\xff\xd9"
        created = self._post_multipart(
            "/api/entries",
            fields={
                "title": "Trpejca fishing memory",
                "village": "Trpejca",
                "region": "southwest",
                "lat": "40.9606",
                "lng": "20.7836",
                "era": "1950s",
                "category": "oral_history",
                "description": "Fishing life on Lake Ohrid.",
                "ocr_media": json.dumps(["old-document.jpg"]),
            },
            files=[
                ("files", "grandfather-story.webm", "audio/webm", audio),
                ("files", "old-document.jpg", "image/jpeg", photo_with_text),
                ("files", "harbour.jpg", "image/jpeg", plain_photo),
            ],
        )
        entry = created["entry"]
        self.assertEqual(created["ai"]["transcribed"], 1)
        self.assertEqual(created["ai"]["ocr"], 1)

        media_by_name = {m["original_name"]: m for m in entry["media"]}
        self.assertIn("Transcript of grandfather-story.webm", media_by_name["grandfather-story.webm"]["text_content"])
        self.assertIn(
            "Handwritten text found in old-document.jpg",
            media_by_name["old-document.jpg"]["text_content"],
        )
        # Images without the "contains text" flag are never sent to OCR.
        self.assertEqual(media_by_name["harbour.jpg"]["text_content"], "")
        self.assertNotIn(("ocr", "harbour.jpg"), self.fake_ai.calls)

        # Transcribed media text is searchable through the normal keyword search.
        _, found = self._get_json("/api/entries?status=all&q=grandfather-story")
        ids = [item["id"] for item in found["entries"]]
        self.assertIn(entry["id"], ids)

    def test_semantic_search_ranks_and_caches_embeddings(self) -> None:
        status, payload = self._get_json("/api/search?q=fishing&limit=3")
        self.assertEqual(status, 200)
        self.assertEqual(payload["mode"], "semantic")
        self.assertGreaterEqual(len(payload["entries"]), 1)
        self.assertIn("score", payload["entries"][0])
        # A second query reuses cached entry embeddings (one embed call per query).
        self._get_json("/api/search?q=fishing%20boats&limit=2")
        embed_calls = [call for call in self.fake_ai.calls if call[0] == "embed"]
        self.assertEqual(len(embed_calls), 3)

    def test_narrate_and_reconstruct_cache_files(self) -> None:
        req = Request(
            f"{self.base_url}/api/ai/narrate",
            data=json.dumps({"entry_id": 1, "lang": "mk"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(req) as resp:
            narration = json.loads(resp.read().decode("utf-8"))
        self.assertTrue(narration["url"].startswith("/ai-cache/"))
        with urlopen(f"{self.base_url}{narration['url']}") as audio_resp:
            self.assertEqual(audio_resp.status, 200)
            self.assertTrue(audio_resp.read().startswith(b"RIFF"))

        req = Request(
            f"{self.base_url}/api/ai/reconstruct",
            data=json.dumps({"entry_id": 1}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(req) as resp:
            image = json.loads(resp.read().decode("utf-8"))
        with urlopen(f"{self.base_url}{image['url']}") as image_resp:
            self.assertEqual(image_resp.status, 200)
            self.assertTrue(image_resp.read().startswith(b"\x89PNG"))
        self.assertEqual(len([c for c in self.fake_ai.calls if c[0] == "image"]), 1)

    def test_direct_transcribe_and_ocr_endpoints(self) -> None:
        stt = self._post_multipart(
            "/api/ai/transcribe",
            fields={"language": "mk"},
            files=[("file", "trpejca.mp3", "audio/mpeg", b"ID3-fake-mp3")],
        )
        self.assertEqual(stt["language"], "mk")
        self.assertIn("Transcript of trpejca.mp3", stt["text"])

        ocr = self._post_multipart(
            "/api/ai/ocr",
            fields={},
            files=[("file", "letter.webp", "image/webp", b"RIFF-webp-bytes")],
        )
        self.assertIn("Handwritten text found in letter.webp", ocr["text"])

        # Reject wrong file types cleanly
        ctype, body = build_multipart_payload(
            fields={},
            files=[("file", "photo.jpg", "image/jpeg", b"fake-jpeg")],
        )
        bad_stt = Request(
            f"{self.base_url}/api/ai/transcribe",
            data=body,
            headers={"Content-Type": ctype},
            method="POST",
        )
        with self.assertRaises(HTTPError) as ctx:
            urlopen(bad_stt)
        self.assertEqual(ctx.exception.code, 400)
        ctx.exception.close()

    def test_ai_service_ocr_and_transcribe_payload_shapes(self) -> None:
        from ai import AIService

        service = AIService(api_key="sk-test-key-1234567890")
        captured_json: list[tuple[str, dict]] = []
        captured_raw: list[tuple[str, str, bytes]] = []

        def fake_post_json(path: str, payload: dict, **_: object) -> dict:
            captured_json.append((path, payload))
            return {"choices": [{"message": {"content": "Извлечен текст"}}]}

        def fake_send(path: str, data: bytes, content_type: str, **_: object) -> bytes:
            captured_raw.append((path, content_type, data))
            return json.dumps({"text": "Транскрипт од Трпејца"}).encode("utf-8")

        service._post_json = fake_post_json  # type: ignore[method-assign]
        service._send = fake_send  # type: ignore[method-assign]

        ocr_text = service.ocr(b"fake-webp", "scan.webp")
        self.assertEqual(ocr_text, "Извлечен текст")
        ocr_path, ocr_payload = captured_json[0]
        self.assertEqual(ocr_path, "/chat/completions")
        self.assertEqual(ocr_payload["model"], "dots.mocr")
        self.assertEqual(ocr_payload["temperature"], 0)
        self.assertEqual(ocr_payload["max_tokens"], 2000)
        self.assertNotIn("chat_template_kwargs", ocr_payload)
        self.assertEqual(len(ocr_payload["messages"]), 1)
        self.assertEqual(ocr_payload["messages"][0]["role"], "user")
        self.assertTrue(
            ocr_payload["messages"][0]["content"][0]["image_url"]["url"].startswith(
                "data:image/webp;base64,"
            )
        )

        stt_res = service.transcribe(b"fake-mp3", "trpejca.mp3", language="mk")
        self.assertEqual(stt_res["text"], "Транскрипт од Трпејца")
        stt_path, stt_ctype, stt_body = captured_raw[0]
        self.assertEqual(stt_path, "/audio/transcriptions")
        self.assertIn("multipart/form-data", stt_ctype)
        self.assertIn(b'name="model"\r\n\r\nwhisper', stt_body)
        self.assertIn(b'name="language"\r\n\r\nmk', stt_body)

        service.transcribe(b"fake-mp3", "trpejca.mp3", language="auto")
        self.assertNotIn(b'name="language"', captured_raw[1][2])

    def test_direct_publish_saves_files_and_reuses_pre_transcripts(self) -> None:
        created = self._post_multipart(
            "/api/entries",
            fields={
                "title": "Direct Bitola Tale",
                "village": "Bitola",
                "region": "pelagonia",
                "lat": "41.0314",
                "lng": "21.3347",
                "era": "1950s",
                "category": "audio_oral",
                "description": "Direct submission from the site.",
                "publish_now": "1",
                "ocr_media": json.dumps(["note.jpg"]),
                "pre_transcripts": json.dumps(
                    {
                        "story.mp3": "Pre-transcribed Macedonian audio",
                        "note.jpg": "Pre-extracted document text",
                    }
                ),
            },
            files=[
                ("files", "story.mp3", "audio/mpeg", b"ID3-fake-mp3"),
                ("files", "note.jpg", "image/jpeg", b"\xff\xd8\xff\xe0JFIF\xff\xd9"),
            ],
        )
        entry = created["entry"]
        self.assertEqual(entry["status"], "approved")
        self.assertEqual(created["ai"]["transcribed"], 1)
        self.assertEqual(created["ai"]["ocr"], 1)
        # Pre-transcripts were reused without extra AI gateway calls.
        self.assertEqual([c for c in self.fake_ai.calls if c[0] in {"transcribe", "ocr"}], [])

        # Entry is immediately visible in approved feed & saved as JSON + transcript files.
        _, approved = self._get_json("/api/entries?status=approved&q=Direct%20Bitola%20Tale")
        self.assertEqual(len(approved["entries"]), 1)

        submissions_dir = self.db_path.parent / "submissions"
        entry_json = submissions_dir / f"entry-{entry['id']}.json"
        transcript_txt = submissions_dir / f"entry-{entry['id']}-transcript.txt"
        self.assertTrue(entry_json.is_file())
        self.assertTrue(transcript_txt.is_file())
        txt_content = transcript_txt.read_text(encoding="utf-8")
        self.assertIn("Pre-transcribed Macedonian audio", txt_content)
        self.assertIn("Pre-extracted document text", txt_content)


if __name__ == "__main__":
    unittest.main()
