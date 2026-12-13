"""Check the encoded canvas size of a finished guide PNG before transfer."""
import argparse
from pathlib import Path
import struct
import sys
import zlib


CANVAS = (1122, 1402)


def check_composition(size):
    width, height = size
    if height <= 0 or abs(5 * width - 4 * height) * 100 > 2 * 4 * height:
        raise ValueError(f"{width} × {height} px source must be 4:5 portrait (±2%). Regenerate before export.")


def check_canvas(path):
    with path.open("rb") as image:
        header = image.read(33)
    if (len(header) != 33 or header[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
            or zlib.crc32(header[12:29]) != int.from_bytes(header[29:33], "big")):
        raise ValueError("invalid PNG header")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != CANVAS:
        raise ValueError(f"{width} × {height} px; expected {CANVAS[0]} × {CANVAS[1]} px")
    print(f"{path}: {width} × {height} px")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", type=Path)
    failed = False
    for path in parser.parse_args().images:
        try:
            check_canvas(path)
        except (OSError, ValueError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
