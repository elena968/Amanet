"""CLI helper for image transcription (OCR) using Amanet's VEZILKA AIService."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ai import AIService
from server import BASE_DIR, _load_dotenv


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Extract text from an image using dots.mocr.")
    parser.add_argument("image_path", help="Path to the image file (JPG, PNG, WEBP).")
    parser.add_argument("-o", "--out", help="Optional output .txt file path.")
    parser.add_argument("-p", "--prompt", help="Optional custom OCR instruction.")
    args = parser.parse_args(argv)

    _load_dotenv(BASE_DIR / ".env")
    service = AIService.from_env()

    src = Path(args.image_path)
    text = service.ocr(src.read_bytes(), src.name, instruction=args.prompt)

    if args.out:
        out_path = Path(args.out)
        out_path.write_text(text, encoding="utf-8")
        print(f"Saved to {out_path}, characters: {len(text)}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
