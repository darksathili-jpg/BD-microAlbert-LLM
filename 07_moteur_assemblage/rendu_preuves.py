"""Produire des contrôles raster indépendants depuis le PDF du pilote."""
from pathlib import Path
import argparse

import fitz
from PIL import Image, ImageDraw, ImageFont

from pilote import ROOT

REFS = ROOT / '01_references_graphiques'


def fit(path, size):
    image = Image.open(path).convert('RGB')
    image.thumbnail(size, Image.Resampling.LANCZOS)
    return image


def montage(paths, destination, columns, title):
    cell_w, cell_h = 720, 570
    start = 74
    rows = (len(paths) + columns - 1) // columns
    canvas = Image.new('RGB', (cell_w * columns, start + cell_h * rows), '#fffdf6')
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
    draw.text((22, 18), title, font=font, fill='#151d2b')
    for idx, (name, p) in enumerate(paths):
        if not p.is_file():
            continue
        x, y = idx % columns * cell_w, idx // columns * cell_h + start
        image = fit(p, (cell_w - 32, cell_h - 44))
        draw.text((x + 16, y), name, font=font, fill='#151d2b')
        canvas.paste(image, (x + (cell_w - image.width) // 2, y + 35))
    canvas.save(destination, quality=93)


def make(output, draft):
    filename = 'Epreuve-NON-LIVRABLE.pdf' if draft else 'MicroAlbert-Chapitre-03.pdf'
    evidence = output / 'preuves'
    for mode, dpi in [('ecran', 96), ('simulation-impression', 300)]:
        with fitz.open(output / filename) as pdf:
            for i, page in enumerate(pdf, start=9):
                page.get_pixmap(dpi=dpi, alpha=False).save(evidence / f'{mode}-P{i:02}.png')
    refs = [(name.stem, name) for name in sorted(REFS.glob('*.png'))]
    pages = [(f'P{i:02}', output / f'P{i:02}.png') for i in range(9, 13)]
    montage(refs + pages, evidence / 'comparatif-references-pilote.jpg', 4,
            'Références originales et chapitre tokens' + (' · épreuve' if draft else ''))
    model = [('R01 · univers', refs[0][1]), ('R02 · tokens', refs[1][1]),
             ('Rotations', output / 'bible' / 'rotations.png'), ('Poses', output / 'bible' / 'poses.png'),
             ('Expressions', output / 'bible' / 'expressions.png'), ('Décors', output / 'bible' / 'decors.png')]
    montage(model, evidence / 'comparatif-modeles.jpg', 3, 'Références et études graphiques du pilote')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output', type=Path)
    cli.add_argument('--epreuve', action='store_true')
    args = cli.parse_args()
    make(args.output, args.epreuve)
