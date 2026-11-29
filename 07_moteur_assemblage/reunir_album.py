"""Composer la couverture et les crédits, puis réunir les chapitres vérifiés."""
import argparse
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import fitz

from album import SVG_HEADER
from pilote import label, load, rect

ROOT = Path(__file__).resolve().parents[1]
ALBUM = ROOT / "10_livraison/album"
PILOTE = ROOT / "10_livraison/pilote"


def enregistrer(dossier, name, content):
    path = dossier / f"{name}.svg"
    path.write_text("\n".join([SVG_HEADER, *content, "</svg>"]) + "\n", encoding="utf-8")
    return path


def couverture(dossier):
    path = dossier / "assets/Couverture.png"
    if not path.is_file():
        raise FileNotFoundError(path)
    return enregistrer(dossier, "Couverture", [
        '<image width="2400" height="1800" preserveAspectRatio="xMidYMid slice" '
        'xlink:href="assets/Couverture.png"/>',
        label(1200, 285, "MicroAlbert", 192, color="#fff7dc", weight="bold", anchor="middle"),
        label(1200, 414, "Voyage au cœur d’un LLM", 93, color="#c5f3ff", weight="bold", anchor="middle"),
        rect(202, 495, 400, 64, "#122445", 15, "#79dffd", 3),
        label(402, 541, "SNT · SECONDE", 40, color="#e0f7ff", weight="bold", anchor="middle"),
    ])


def credits(dossier):
    lines = [
        "MicroAlbert AI Comic Studio",
        "Voyage au cœur d’un LLM · SNT, seconde",
        "",
        "Travail éditorial et fabrication avec Codex.",
        "Illustrations originales générées avec ImageGen à partir",
        "des quatre références graphiques du projet.",
        "",
        "Mesures de tokenisation GPT-2 effectuées avec tiktoken.",
        "Les scènes d’apprentissage, vecteurs et probabilités signalés",
        "comme fictifs servent à expliquer les mécanismes.",
        "",
        "Référence scientifique : Sebastian Raschka, Manning, 2025,",
        "Build a Large Language Model (From Scratch).",
        "",
        "Police DejaVu Sans et police de repli Noto Sans Symbols 2.",
        "Sources éditables et licences de polices dans le dépôt officiel.",
    ]
    return enregistrer(dossier, "Credits", [
        rect(0, 0, 2400, 1800, "#fffdf6"),
        label(130, 214, "Crédits", 114, weight="bold"),
        *[label(130, 345 + i*68, line, 45) for i, line in enumerate(lines)],
    ])


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--habillage-seul", action="store_true", help="Exporter uniquement couverture et crédits.")
    args = cli.parse_args()
    front, back = couverture(ALBUM), credits(ALBUM)
    subprocess.run(["inkscape", str(front), "--export-dpi=300", "-o", str(ALBUM / "Couverture.png")], check=True)
    if args.habillage_seul:
        return
    chapitres = load("05_storyboard/planches.json")[::4]
    with TemporaryDirectory() as temp, fitz.open() as volume:
        for svg in (front, back):
            path = Path(temp) / f"{svg.stem}.pdf"
            subprocess.run(["inkscape", str(svg), "-o", str(path)], check=True)
        with fitz.open(Path(temp) / "Couverture.pdf") as page:
            volume.insert_pdf(page)
        sommaire = [[1, "Couverture", 1]]
        for chapter in chapitres:
            n = chapter["chapter"]
            source = PILOTE if n == 3 else ALBUM
            with fitz.open(source / f"MicroAlbert-Chapitre-{n:02}.pdf") as part:
                if part.page_count != 4:
                    raise ValueError(f"Chapitre {n} : quatre planches attendues")
                sommaire.append([1, chapter["chapter_title"], volume.page_count + 1])
                volume.insert_pdf(part)
        with fitz.open(Path(temp) / "Credits.pdf") as page:
            volume.insert_pdf(page)
        sommaire.append([1, "Crédits", 50])
        assert volume.page_count == 50
        volume.set_toc(sommaire)
        volume.set_metadata({"title": "MicroAlbert — Voyage au cœur d’un LLM", "subject": "Seconde · SNT"})
        volume.rewrite_images(quality=94)
        volume.save(ALBUM / "MicroAlbert-Volume-SNT.pdf", garbage=4, deflate=True)


if __name__ == "__main__":
    main()
