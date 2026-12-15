#!/usr/bin/env python3
"""Hand in the loaf picture: validate the shipped PNG, copy it to the output dir.

Standard library only, deterministic: the same entry.png bytes every run.
The picture itself is drawn by draw.py (Pillow, development only).
"""
import os
import struct
from pathlib import Path

MAX_BYTES = 1024 * 1024
MAX_EDGE = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def find_image() -> Path:
    here = Path(__file__).resolve().parent
    for cand in (here / "entry.png", Path("/bot/entry.png"), Path("entry.png")):
        if cand.is_file():
            return cand
    raise SystemExit("entry.png not found beside main.py")


def main() -> None:
    data = find_image().read_bytes()
    if not data.startswith(PNG_SIG) or data[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if len(data) > MAX_BYTES or width > MAX_EDGE or height > MAX_EDGE:
        raise SystemExit(f"entry.png over gate caps: {len(data)} bytes, {width}x{height}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if Path("/output").exists() else "."))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
