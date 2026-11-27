"""Verify the normalized wording of each dialog in the editable P09 trial."""
import argparse
import json
import re
import subprocess
import unicodedata
from pathlib import Path
from xml.etree import ElementTree

SVG = {"svg": "http://www.w3.org/2000/svg"}


def canonical(text):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", text)).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("storyboard", type=Path)
    parser.add_argument("svg", type=Path)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    page = json.loads(args.storyboard.read_text())[8]
    source = ElementTree.parse(args.svg).getroot()
    pdf_text = canonical(subprocess.check_output(
        ["pdftotext", "-raw", str(args.pdf), "-"], text=True
    ))
    for i, panel in enumerate(page["panels"], 1):
        dialog_id = f"P09C{i}"
        lines = source.findall(f".//svg:g[@id='dialogue-{dialog_id}']/svg:text", SVG)
        actual = canonical(" ".join(element.text for element in lines))
        assert actual == canonical(panel["text"]), (dialog_id, actual, panel["text"])
        assert actual in pdf_text, (dialog_id, "texte absent du PDF")
        print(f"{dialog_id} — texte exact dans le SVG et le PDF")


if __name__ == "__main__":
    main()
