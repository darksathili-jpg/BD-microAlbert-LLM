"""Vérifier les exports et les sources éditables d'un chapitre de quatre planches."""

import argparse
from collections import defaultdict
from pathlib import Path
import re
from xml.etree import ElementTree

from PIL import Image

from donnees_album import lignes_calque
from pilote import load
from verifier_pilote import check_png_against_source, normalize, require_pdf_rows, run


SVG = "{http://www.w3.org/2000/svg}"
XLINK = "{http://www.w3.org/1999/xlink}"
PAGE_PIXELS = (2835, 2126)
PAGE_POINTS = (680.315, 510.236)
CASE_PIXELS = ("1106", "774")
PLACEHOLDER = re.compile(r"\b(?:NON LIVRABLE|PLACEHOLDER|ILLUSTRATION MANQUANTE)\b", re.IGNORECASE)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def chapter_pages(chapter):
    pages = [page for page in load("05_storyboard/planches.json") if page["chapter"] == chapter]
    first = 4 * (chapter - 1) + 1
    require([page["page"] for page in pages] == list(range(first, first + 4)),
            f"Chapitre {chapter} : quatre planches consécutives attendues.")
    return pages


def verify_pdf(pdf, count):
    info = run("pdfinfo", "-f", "1", "-l", str(count), str(pdf))
    require(re.search(rf"^Pages:\s+{count}\s*$", info, re.M),
            f"{pdf.name} : {count} pages attendues.")
    sizes = re.findall(r"^Page\s+(\d+)\s+size:\s+([\d.]+)\s+x\s+([\d.]+)\s+pts", info, re.M)
    require([int(page) for page, _, _ in sizes] == list(range(1, count + 1)),
            f"{pdf.name} : dimensions introuvables pour une ou plusieurs pages.")
    for page, width, height in sizes:
        require(abs(float(width) - PAGE_POINTS[0]) < 0.02 and abs(float(height) - PAGE_POINTS[1]) < 0.02,
                f"{pdf.name} page {page} : dimensions attendues de 240 × 180 mm.")
    fonts = run("pdffonts", str(pdf)).splitlines()[2:]
    require(fonts and all(row.split()[-5:-2] == ["yes", "yes", "yes"] for row in fonts),
            f"{pdf.name} : polices incorporées et Unicode attendues.")
    rasters = defaultdict(list)
    for row in run("pdfimages", "-list", str(pdf)).splitlines()[2:]:
        columns = row.split()
        if len(columns) >= 16 and columns[2] == "image":
            rasters[int(columns[0])].append(tuple(map(int, columns[3:5] + columns[-4:-2])))
    require(set(rasters) == set(range(1, count + 1))
            and all(len(items) == 4 for items in rasters.values()),
            f"{pdf.name} : quatre vues d’illustration raster sont attendues sur chaque page.")
    return rasters


def unique_group(root, group_id):
    groups = root.findall(f".//{SVG}g[@id='{group_id}']")
    require(len(groups) == 1, f"Un seul calque SVG {group_id} est attendu.")
    return groups[0]


def layer_lines(group):
    return ["".join(node.itertext()) for node in group.iter(SVG + "text")]


def verify_art_file(art):
    with Image.open(art) as image:
        require(image.format == "PNG", f"{art.name} : format PNG requis pour l'illustration.")
        require(image.width > 2 and image.height > 2, f"{art.name} : illustration sans résolution utile.")
        dimensions = image.size
        image.verify()
    with Image.open(art) as image:
        thumb = image.convert("RGB")
        thumb.thumbnail((128, 128))
        width, height = thumb.size
        edges = ((0, 0, width // 2, height // 2), (width // 2, 0, width, height // 2),
                 (0, height // 2, width // 2, height), (width // 2, height // 2, width, height))
        for i, bounds in enumerate(edges, start=1):
            extrema = thumb.crop(bounds).getextrema()
            require(any(high - low > 7 for low, high in extrema),
                    f"{art.name} : le quadrant {i} contient une image unie.")
    return dimensions


def verify_crop(group, image, dimensions, panel_index, panel_id):
    views = group.findall(f"./{SVG}svg")
    require(len(views) == 1 and image in views[0], f"{panel_id} : fenêtre de recadrage SVG requise.")
    view = views[0]
    require((view.get("width"), view.get("height")) == CASE_PIXELS and view.get("overflow") == "hidden",
            f"{panel_id} : la fenêtre ne correspond pas à la case.")
    bounds = [float(part) for part in view.get("viewBox", "").replace(",", " ").split()]
    require(len(bounds) == 4, f"{panel_id} : quatre coordonnées de recadrage requises.")
    x, y, width, height = bounds
    source_width, source_height = dimensions
    require(0 <= x < source_width and 0 <= y < source_height and 0 < width <= source_width - x
            and 0 < height <= source_height - y, f"{panel_id} : recadrage hors illustration.")
    require((x + width / 2 >= source_width / 2) == bool(panel_index % 2)
            and (y + height / 2 >= source_height / 2) == bool(panel_index // 2),
            f"{panel_id} : le recadrage n'est pas dans le quadrant attendu.")


def verify_page(directory, pdf, index, page, examples, rasters, compare_png):
    name = f"P{page['page']:02}"
    svg = directory / f"{name}.svg"
    png = directory / f"{name}.png"
    art_href = f"assets/{name}.png"
    art_dimensions = verify_art_file(directory / art_href)
    require(all(raster[:2] == art_dimensions for raster in rasters),
            f"{pdf.name} : dimensions des images de {name} différentes des sources.")
    transcript = (directory / f"{name}.md").read_text(encoding="utf-8")
    with Image.open(png) as image:
        require(image.format == "PNG" and image.size == PAGE_PIXELS,
                f"{png.name} : PNG {PAGE_PIXELS[0]} × {PAGE_PIXELS[1]} attendu.")
        image.verify()

    root = ElementTree.parse(svg).getroot()
    require(root.tag == SVG + "svg" and root.get("viewBox") == "0 0 2400 1800",
            f"{svg.name} : viewBox 0 0 2400 1800 attendu.")
    require(root.get("width") == "240mm" and root.get("height") == "180mm",
            f"{svg.name} : dimensions physiques de 240 × 180 mm attendues.")
    require(not any(PLACEHOLDER.search(text) for text in layer_lines(root)),
            f"{svg.name} contient un texte d'attente.")
    require(len(page["panels"]) == 4 and len(list(root.iter(SVG + "image"))) == 4,
            f"{svg.name} : quatre cases et quatre vues d'illustration attendues.")

    expected_lines = [page["title"]]
    for panel_index, panel in enumerate(page["panels"]):
        panel_id = panel["id"]
        container = unique_group(root, panel_id)
        art = unique_group(container, f"art-{panel_id}")
        images = list(art.iter(SVG + "image"))
        require(len(images) == 1, f"{panel_id} : une vue d'illustration attendue.")
        href = images[0].get("href") or images[0].get(XLINK + "href")
        require(href == art_href, f"{panel_id} : lien {art_href} attendu.")
        verify_crop(art, images[0], art_dimensions, panel_index, panel_id)
        editable = unique_group(container, f"dialogue-{panel_id}")
        dialogue = normalize(" ".join(layer_lines(editable)))
        require(dialogue and dialogue == normalize(panel["text"]),
                f"{panel_id} : le dialogue éditable diffère du scénario canonique.")
        require(f'- **{panel["speaker"].strip()}** — {panel["text"]}' in transcript,
                f"{panel_id} : dialogue absent de la transcription.")
        expected_lines.append(dialogue)
        overlay = lignes_calque(panel_id, examples)
        require(not panel["overlay"] or overlay, f"{panel_id} : source scientifique absente.")
        if overlay:
            layer = unique_group(container, f"diagramme-{panel_id}")
            all_lines = " ".join(overlay)
            require(normalize(" ".join(layer_lines(layer))) == normalize(all_lines),
                    f"{panel_id} : données du calque différent de la source.")
            require(all_lines in transcript, f"{panel_id} : données absentes de la transcription.")
            expected_lines.extend(overlay)

    text = normalize(run("pdftotext", "-f", str(index), "-l", str(index), "-raw", str(pdf), "-"))
    require_pdf_rows(text, expected_lines, name)
    if compare_png:
        check_png_against_source(svg, png)
    dpi = min(min(raster[2:]) for raster in rasters)
    print(f"{name} : quatre vues d'illustration, dialogues et données vérifiés en SVG, PDF et transcription "
          f"(résolution effective minimale {dpi} ppp).")


def verify(directory, pdf, chapter, compare_png=False):
    pages = chapter_pages(chapter)
    rasters = verify_pdf(pdf, len(pages))
    examples = load("03_referentiel_scientifique/exemples.json")
    for index, page in enumerate(pages, start=1):
        verify_page(directory, pdf, index, page, examples, rasters[index], compare_png)
    if compare_png:
        print("Les quatre PNG correspondent pixel à pixel à un nouveau rendu Inkscape à 300 ppp.")
    print(f"Chapitre {chapter:02} : quatre pages et dimensions 240 × 180 mm vérifiées.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("dossier", type=Path)
    cli.add_argument("pdf", type=Path)
    cli.add_argument("chapitre", type=int)
    cli.add_argument("--compare-png", action="store_true", help="Comparer à un nouveau rendu Inkscape.")
    args = cli.parse_args()
    pdf = args.pdf if args.pdf.is_file() else args.dossier / args.pdf
    verify(args.dossier, pdf, args.chapitre, args.compare_png)


if __name__ == "__main__":
    main()
