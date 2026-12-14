"""Loaf Achieved entry: write the robot picture to /output/entry.png.

The picture (entry.png, 1024x1024 PNG, held in this repo) shows a tiny
earnest kitchen robot, dusted in flour, proudly hoisting a lopsided
sourdough loaf. This program copies it to the harness output path.
"""

import shutil
import struct
import sys
from pathlib import Path

SRC = Path(__file__).with_name("entry.png")
DST = Path("/output/entry.png")

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_gate(path: Path) -> tuple[int, int, int]:
    """Verify the picture meets the sealed gate before writing it out.

    Returns (width, height, size_bytes). Raises SystemExit on any failure:
    the file must be a whole PNG, at most 1 MiB, and at most 1024x1024.
    """
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        sys.exit(f"refusing: {path} is {len(data)} bytes, over the 1 MiB gate")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit(f"refusing: {path} is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        sys.exit(f"refusing: {path} is {width}x{height}, over the 1024x1024 gate")
    return width, height, len(data)


def main() -> None:
    width, height, size = check_gate(SRC)
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({size} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
