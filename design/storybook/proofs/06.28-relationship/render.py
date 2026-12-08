"""Render the review proof from the pinned template and corrected background."""
import argparse
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
KIT = ROOT / "design/storybook"
sys.path.insert(0, str(ROOT / "scripts"))
import assemble_guide

TEMPLATE = "480d0ccf9e412756024515a79bc47a4434fd762f"
BACKGROUND = "cc5802a7788ffa17ff582a443189fb0126574284"


def from_git(revision, filename):
    return subprocess.check_output(
        ["git", "show", f"{revision}:design/storybook/{filename}"], cwd=ROOT
    )


def render(destination):
    # Keep the prerequisite objects pinned and never alter the shared kit.
    with tempfile.TemporaryDirectory(dir=ROOT) as workspace:
        staged = Path(workspace)
        (staged / "fonts").symlink_to(KIT / "fonts", target_is_directory=True)
        for name in ["owl-shelf-curious.png", "takeaway-scroll.png"]:
            (staged / name).symlink_to(KIT / name)
        (staged / "background-refined.png").write_bytes(
            from_git(BACKGROUND, "background-refined.png")
        )
        template = ET.fromstring(from_git(TEMPLATE, "template.svg"))
        for image in template.iter():
            asset = image.get("data-asset")
            if asset == "background.png":
                image.set("data-asset", "background-refined.png")
            if asset == "owl-shelf.png":
                image.set("data-asset", "owl-shelf-curious.png")
        ET.ElementTree(template).write(staged / "template.svg", encoding="utf-8")
        assemble_guide.KIT = staged
        assembled = ET.fromstring(assemble_guide.assemble(HERE / "composition.json"))
        xlink = "http://www.w3.org/1999/xlink"
        ET.register_namespace("xlink", xlink)
        for node in assembled.iter():
            if "href" in node.attrib:
                node.set(f"{{{xlink}}}href", node.attrib.pop("href"))
        style = assembled.find(f".//{{{assemble_guide.SVG}}}style")
        style.text = style.text.replace("Storybook, serif", "Storybook, 'Liberation Serif', serif")
        ET.ElementTree(assembled).write(destination, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    render(parser.parse_args().output)
