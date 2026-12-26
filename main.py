#!/usr/bin/env python3
"""High Noon on the Rug — wordless standoff entry.

Copies the bundled entry.png (robot vacuum vs. one stubborn sock,
1024x1024, no text) to the output path. Defaults to /output/entry.png;
pass an optional path argument to write elsewhere (for local testing).
Standard library only.
"""
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024  # 1 MiB


def validate_png(path: Path) -> None:
    """Fail loudly if the bundled image is not a 1024x1024 PNG <= 1 MiB."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])  # IHDR width/height
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"{path} is {width}x{height}, expected 1024x1024")


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    validate_png(source)
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
