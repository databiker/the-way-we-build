#!/usr/bin/env python3
"""Assemble a guide from the fixed storybook kit and editable SVG teaching content."""

import argparse
import base64
import copy
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "design/storybook"
SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)


def source(path):
    resolved = (ROOT / path).resolve()
    if not resolved.is_relative_to(ROOT):
        raise ValueError("Source paths must remain inside the repository")
    return resolved


def embed_png(node, path):
    encoded = base64.b64encode(source(path).read_bytes()).decode("ascii")
    node.set("href", "data:image/png;base64," + encoded)


def assemble(composition):
    data = json.loads(composition.read_text())
    # Fail early if the composition points to a missing canonical guide.
    source(data["guide"]).read_text()
    tree = ET.parse(KIT / "template.svg")
    root = tree.getroot()
    for node in root.iter():
        if node.text and node.text.startswith("{{"):
            node.text = data[node.text[2:-2]]
        asset = node.attrib.pop("data-asset", None)
        if asset:
            embed_png(node, KIT / asset)
    style = root.find(f".//{{{SVG}}}style")
    for weight, name in [(400, "Regular"), (700, "Bold")]:
        font = (KIT / f"fonts/LiberationSerif-{name}.ttf").read_bytes()
        style.text += ("@font-face {font-family:Storybook;font-weight:" + str(weight)
                       + ";src:url(data:font/ttf;base64," + base64.b64encode(font).decode()
                       + ") format('truetype');}")
    diagram_path = source(data["diagram"])
    diagram = ET.parse(diagram_path).getroot()
    for image in diagram.iter(f"{{{SVG}}}image"):
        href = image.get("href", "")
        if href.endswith(".png") and ":" not in href:
            embed_png(image, diagram_path.parent / href)
    target = root.find(f".//{{{SVG}}}g[@id='teaching-content']")
    target.extend(copy.deepcopy(list(diagram)))
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("composition", type=Path, help="Guide composition JSON")
    parser.add_argument("--out", required=True, type=Path, help="Self-contained SVG output")
    args = parser.parse_args()
    args.out.write_bytes(assemble(args.composition))
    print(f"Assembled {args.out}")


if __name__ == "__main__":
    main()
