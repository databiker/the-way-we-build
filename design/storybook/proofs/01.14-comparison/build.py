"""Render the comparison using the canonical assembler and reviewed kit inputs."""
import argparse
import base64
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from assemble_guide import SVG, assemble

BACKGROUND = "8537bf27eb597d1fd5c0b3af2ad47a5d0e8ad532"
CURIOUS_OWL = "7ff4a77cf3dcb5c86a064b4897e748e37b073050"


def build(output):
    root = ET.fromstring(assemble(HERE / "composition.json"))
    style = root.find(f".//{{{SVG}}}style")
    style.text = style.text.replace("Storybook, serif", "Storybook, 'Liberation Serif', serif")
    frame = root.find(f"{{{SVG}}}g[@id='fixed-surroundings']")
    background = frame.find(f"{{{SVG}}}image")
    owl = frame.find(f"{{{SVG}}}svg/{{{SVG}}}image")
    for image, blob in [(background, BACKGROUND), (owl, CURIOUS_OWL)]:
        png = subprocess.check_output(["git", "cat-file", "blob", blob], cwd=ROOT)
        image.set("href", "data:image/png;base64," + base64.b64encode(png).decode("ascii"))
    ET.ElementTree(root).write(output, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
