"""CLI helper for speech-to-text transcription using Amanet's VEZILKA AIService."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ai import AIService
from server import BASE_DIR, _load_dotenv


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Transcribe an audio file using whisper.")
    parser.add_argument("audio_path", help="Path to the audio file (MP3, WAV, OGG, M4A, WEBM).")
    parser.add_argument("-l", "--language", default="mk", help="Language code (default: mk, or auto).")
    parser.add_argument("-o", "--out", help="Optional output .txt file path.")
    args = parser.parse_args(argv)

    _load_dotenv(BASE_DIR / ".env")
    service = AIService.from_env()

    src = Path(args.audio_path)
    result = service.transcribe(src.read_bytes(), src.name, language=args.language)
    text = result["text"]

    if args.out:
        out_path = Path(args.out)
        out_path.write_text(text, encoding="utf-8")
        print(f"Saved to {out_path}, characters: {len(text)}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
