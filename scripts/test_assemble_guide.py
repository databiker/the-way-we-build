"""Check the fixed-asset and repeatability promises of the storybook assembly."""

import base64
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

from assemble_guide import assemble, ROOT, SVG

COMPOSITION = ROOT / "book/01-the-worker/01-models-and-reasoning/03-what-happens-when-a-model-answers/source/01.13-composition.json"


def composition_paths(root):
    return sorted(path for path in root.rglob("*.json")
                  if path.name == "composition.json" or path.name.endswith("-composition.json"))


class StorybookAssemblyTest(unittest.TestCase):
    def test_composition_discovery_includes_both_source_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "guide/source"
            source.mkdir(parents=True)
            expected = [source / "01.13-composition.json", source / "composition.json"]
            for path in expected + [source / "notes.json"]:
                path.write_text("{}")
            self.assertEqual(expected, composition_paths(root))

    def test_diagram_embeds_its_local_png(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            directory = Path(tmp)
            art = ROOT / "design/objects/takeaway-scroll.png"
            (directory / "art.png").write_bytes(art.read_bytes())
            diagram = directory / "diagram.svg"
            diagram.write_text(f'<svg xmlns="{SVG}"><image href="art.png"/></svg>')
            data = json.loads(COMPOSITION.read_text())
            data["diagram"] = str(diagram.relative_to(ROOT))
            recipe = directory / "recipe.json"
            recipe.write_text(json.dumps(data))
            root = ET.fromstring(assemble(recipe))
        image = root.find(f".//{{{SVG}}}g[@id='teaching-content']/{{{SVG}}}image")
        self.assertEqual(art.read_bytes(), base64.b64decode(image.attrib["href"].split(",", 1)[1]))

    def test_repeatable_and_embeds_exact_source_assets(self):
        recipes = composition_paths(ROOT / "book")
        self.assertIn(COMPOSITION, recipes)
        for recipe in recipes:
            with self.subTest(recipe=recipe.relative_to(ROOT)):
                first = assemble(recipe)
                self.assertEqual(first, assemble(recipe))
                root = ET.fromstring(first)
                surroundings = root.find(f"{{{SVG}}}g[@id='fixed-surroundings']")
                images = list(surroundings.iter(f"{{{SVG}}}image"))
                self.assertEqual(3, len(images))
                sources = ["backgrounds/background-refined.png", "characters/owl-shelf.png",
                           "objects/takeaway-scroll.png"]
                for image, filename in zip(images, sources):
                    embedded = base64.b64decode(image.attrib["href"].split(",", 1)[1])
                    self.assertEqual((ROOT / "design" / filename).read_bytes(), embedded)
                self.assertNotIn(b"{{", first)
                self.assertNotIn(b"data-asset", first)

    def test_changing_guide_copy_leaves_surroundings_identical(self):
        first = ET.fromstring(assemble(COMPOSITION))
        data = json.loads(COMPOSITION.read_text())
        data["title"] = "A different teaching question"
        data["takeaway"] = "A different takeaway with <literal> & editable text."
        with tempfile.TemporaryDirectory() as tmp:
            recipe = Path(tmp) / "recipe.json"
            recipe.write_text(json.dumps(data))
            second = ET.fromstring(assemble(recipe))
        selector = f"{{{SVG}}}g[@id='fixed-surroundings']"
        self.assertEqual(ET.tostring(first.find(selector)), ET.tostring(second.find(selector)))
        self.assertNotEqual(ET.tostring(first), ET.tostring(second))


if __name__ == "__main__":
    unittest.main()
