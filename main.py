#!/usr/bin/env python3
"""Sofa Fluff Denial — Halo of Innocence.

The judged picture ships next to this script as image.jpg: a golden
retriever sitting proudly inside an exploded sofa cushion, a ring of
white stuffing hovering over its head, acting as if nothing happened.
Running the script copies that picture to the gate's output path.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "image.jpg"
DESTINATION = Path("/output/entry.png")
SIZE_LIMIT = 1_048_576  # gate: at most 1 MiB


def deliver() -> None:
    payload = SOURCE.read_bytes()
    if payload[:2] != b"\xff\xd8" or payload[-2:] != b"\xff\xd9":
        raise SystemExit("image.jpg is not a complete JPEG")
    if len(payload) > SIZE_LIMIT:
        raise SystemExit("image.jpg is larger than the 1 MiB gate")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    if DESTINATION.stat().st_size != len(payload):
        raise SystemExit("copied picture does not match image.jpg")


if __name__ == "__main__":
    deliver()
