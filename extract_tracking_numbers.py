#!/usr/bin/env python3
"""Extract STO tracking numbers from label images using RapidOCR."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Iterable, Sequence, Tuple

try:
    from rapidocr_onnxruntime import RapidOCR
except ImportError as exc:  # pragma: no cover - guard for missing dependency
    raise SystemExit(
        "RapidOCR is not installed. Activate the virtualenv (source venv/bin/activate) "
        "or install rapidocr-onnxruntime before running this script."
    ) from exc


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract tracking numbers from shipping-label photos.")
    parser.add_argument(
        "--image-dir",
        type=Path,
        default=Path.cwd() / "source",
        help="Folder containing label images (default: ./source)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path.cwd() / "out" / "tracking_numbers.csv",
        help="Where to write the CSV summary (default: ./out/tracking_numbers.csv)",
    )
    parser.add_argument(
        "--min-digits",
        type=int,
        default=13,
        help="Ignore OCR hits shorter than this many characters (default: 13)",
    )
    parser.add_argument(
        "--extensions",
        nargs="+",
        default=[".jpg", ".jpeg", ".png"],
        help="Image file extensions to include (default: .jpg .jpeg .png)",
    )
    return parser.parse_args()


def find_images(image_dir: Path, extensions: Sequence[str]) -> list[Path]:
    normalized = {ext if ext.startswith('.') else f'.{ext}' for ext in extensions}
    normalized = {ext.lower() for ext in normalized}
    return sorted(
        path for path in image_dir.iterdir() if path.is_file() and path.suffix.lower() in normalized
    )


def normalise_candidate(text: str) -> str:
    candidate = re.sub(r"[^A-Z0-9]", "", text.upper())
    if candidate and any(ch.isdigit() for ch in candidate):
        return candidate
    return ""


def pick_tracking_number(
    ocr_items: Iterable[Tuple[Iterable[Iterable[float]], str, float]],
    min_digits: int,
) -> str:
    """Return the best high-confidence alphanumeric string from an OCR result."""
    candidates = []
    for _coords, text, score in ocr_items:
        candidate = normalise_candidate(text)
        if len(candidate) >= min_digits:
            score_val = (score or 0.0) + (0.01 if any(ch.isalpha() for ch in candidate) else 0.0)
            candidates.append((score_val, len(candidate), candidate))
    if not candidates:
        return ""
    _best_score, _length, best_candidate = max(candidates, key=lambda item: (item[0], item[1]))
    return best_candidate


def main() -> int:
    args = parse_args()

    image_dir = args.image_dir.expanduser().resolve()
    output_csv = args.output.expanduser()
    output_csv.parent.mkdir(parents=True, exist_ok=True)

    if not image_dir.exists():
        raise SystemExit(f"Image directory not found: {image_dir}")

    images = find_images(image_dir, args.extensions)
    if not images:
        raise SystemExit(
            f"No images matching extensions {', '.join(args.extensions)} found under {image_dir}"
        )

    ocr = RapidOCR()
    rows = []
    missing = []

    for path in images:
        result, _ = ocr(str(path))
        tracking = pick_tracking_number(result, args.min_digits)
        if not tracking:
            missing.append(path.name)
        rows.append((path.name, tracking))

    with output_csv.open("w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["image", "tracking_number"])
        writer.writerows(rows)

    if missing:
        print("Images with no tracking number detected:", file=sys.stderr)
        for name in missing:
            print(f"  {name}", file=sys.stderr)
    else:
        print("Tracking numbers extracted for all images.", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
