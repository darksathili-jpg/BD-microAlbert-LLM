"""Compose P09 from a single four-panel PNG using the original editable compositor."""
import argparse
import importlib.util
import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("studio", type=Path, help="Project root containing original story and compositor.")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    spec = importlib.util.spec_from_file_location(
        "pilote", args.studio / "07_moteur_assemblage" / "pilote.py"
    )
    studio = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(studio)
    settings = json.loads((output / "C-placements.json").read_text())
    art = output / "C-art.png"
    with Image.open(art) as image:
        native_w, native_h = image.size
    with TemporaryDirectory() as temporary:
        intermediate = Path(temporary)
        (intermediate / "assets").mkdir()
        keys = [f"P09C{n}" for n in range(1, 5)]
        for key in keys:
            (intermediate / "assets" / f"{key}.png").symlink_to(art)
        page = studio.load("05_storyboard/planches.json")[8]
        examples = studio.load("03_referentiel_scientifique/exemples.json")
        studio.compose(page, examples, intermediate, False, settings["lettering"])
        source = (intermediate / "P09.svg").read_text()
    for key in keys:
        left, top, width, height = settings["frames"][key]
        assert 0 <= left < left + width <= native_w
        assert 0 <= top < top + height <= native_h
        original = (
            f'<image width="1106" height="774" preserveAspectRatio="xMidYMid slice" '
            f'xlink:href="assets/{key}.png"/>'
        )
        frame = (
            f'<svg width="1106" height="774" viewBox="{left} {top} {width} {height}" '
            f'preserveAspectRatio="xMidYMid slice">'
            f'<image width="{native_w}" height="{native_h}" xlink:href="C-art.png"/>'
            '</svg>'
        )
        assert original in source, key
        source = source.replace(original, frame)
    assert not re.search(r'xlink:href="assets/', source)
    (output / "C-P09.svg").write_text(source, encoding="utf-8")


if __name__ == "__main__":
    main()
