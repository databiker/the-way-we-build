"""Export a finished guide PNG onto the publication canvas (requires Pillow)."""
import argparse
from pathlib import Path
import shutil
from tempfile import NamedTemporaryFile

from PIL import Image, ImageOps

from check_guide_canvas import CANVAS, check_canvas, check_composition


def export(source, destination):
    if source.resolve() == destination.resolve():
        raise ValueError("Choose a separate output path to preserve the source PNG.")
    with Image.open(source, formats=["PNG"]) as image:
        check_composition(image.size)
        image.load()
        with NamedTemporaryFile(dir=destination.parent, delete=False) as temp:
            pending = Path(temp.name)
        try:
            if image.size == CANVAS:
                shutil.copyfile(source, pending)
            else:
                artwork = ImageOps.contain(image.convert("RGBA"), CANVAS, Image.Resampling.LANCZOS)
                page = Image.new("RGB", CANVAS, "#f4e6c8")
                offset = tuple((edge - art) // 2 for edge, art in zip(CANVAS, artwork.size))
                page.paste(artwork, offset, artwork.getchannel("A"))
                page.save(pending, format="PNG")
            check_canvas(pending)
            pending.replace(destination)
        finally:
            pending.unlink(missing_ok=True)
    print(f"Exported {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        export(args.source, args.destination)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
