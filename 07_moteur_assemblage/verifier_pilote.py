"""Vérifier les sorties du pilote avant leur revue graphique manuelle."""
import argparse
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unicodedata
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image, ImageChops

from pilote import ROOT, load

sys.path.insert(0, str(ROOT / "08_audit"))
from trace_scientifique import layer_text, scientific_layers

SVG = '{http://www.w3.org/2000/svg}'
XLINK = '{http://www.w3.org/1999/xlink}'


def run(*args):
    return subprocess.check_output(args, text=True)


def normalize(text):
    return ' '.join(unicodedata.normalize('NFKC', text).split())


def check_png_against_source(source, png):
    """Vérifier les pixels mis en page, y compris les calques scientifiques."""
    with TemporaryDirectory(prefix='microalbert-png-') as folder:
        fresh = Path(folder) / png.name
        subprocess.run(
            ['inkscape', str(source), '--export-dpi=300', '-o', str(fresh)],
            check=True, capture_output=True, text=True,
        )
        with Image.open(png) as saved, Image.open(fresh) as rebuilt:
            assert saved.size == rebuilt.size, png.name
            difference = ImageChops.difference(saved.convert('RGBA'), rebuilt.convert('RGBA'))
            assert all(channel.getbbox() is None for channel in difference.split()), (
                f'{png.name} ne correspond pas au SVG rendu à nouveau avec Inkscape'
            )


def require_pdf_rows(pdf_text, rows, page):
    offset = 0
    for row in rows:
        needle = re.escape(normalize(row))
        match = re.search(r'(?<!\w)' + needle + r'(?!\w)', pdf_text[offset:])
        assert match is not None, (page, row)
        offset += match.end()


def verify(output, draft, compare_png=False):
    filename = 'Epreuve-NON-LIVRABLE.pdf' if draft else 'MicroAlbert-Chapitre-03.pdf'
    pdf = str(output / filename)
    info = run('pdfinfo', pdf)
    assert re.search(r'^Pages:\s+4$', info, re.M)
    assert re.search(r'^Page size:\s+680\.315 x 510\.236 pts', info, re.M)
    fonts = run('pdffonts', pdf).splitlines()[2:]
    assert fonts and all(row.split()[-5:-2] == ['yes', 'yes', 'yes'] for row in fonts)
    examples = load('03_referentiel_scientifique/exemples.json')
    fixture = examples["tokenisation_gpt2"]
    decoded = b"".join(bytes(token["octets"]) for token in fixture["tokens"]).decode("utf-8")
    assert decoded == fixture["texte_original"] == fixture["texte_decode"] == examples["question"]
    for idx, page in enumerate(load('05_storyboard/planches.json')[8:12], start=1):
        name = f"P{page['page']:02}"
        png_path = output / f'{name}.png'
        source_path = output / f'{name}.svg'
        with Image.open(png_path) as bitmap:
            assert bitmap.size == (2835, 2126)
            bitmap.verify()
        source = ElementTree.parse(source_path)
        if compare_png:
            check_png_against_source(source_path, png_path)
        assert source.getroot().get('viewBox') == '0 0 2400 1800'
        svg_text = ' '.join(t.text or '' for t in source.iter(SVG + 'text'))
        pdf_text = normalize(run('pdftotext', '-f', str(idx), '-l', str(idx), '-raw', pdf, '-'))
        for panel in page['panels']:
            id_ = panel['id']
            act = panel['text']
            assert normalize(' '.join(layer_text(source, f'dialogue-{id_}'))) == normalize(act), id_
            assert normalize(act) in pdf_text, id_
            letter = source.find(f".//{SVG}g[@id='dialogue-{id_}']")
            assert letter is not None, id_
        for item in source.iter(SVG + 'image'):
            assert (output / item.attrib[XLINK + 'href']).is_file()
        if not draft:
            assert len(list(source.iter(SVG + 'image'))) == 4
            assert 'NON LIVRABLE' not in svg_text
        for group_id, rows in scientific_layers(page["page"], examples).items():
            assert layer_text(source, group_id) == rows, (name, group_id)
            require_pdf_rows(pdf_text, rows, name)
        print(f'{name} OK : dimensions, dialogues, calques, ressources, extraction PDF.')
    if compare_png:
        print('Les quatre PNG correspondent pixel à pixel aux SVG rendus à 300 ppp.')
    print('4 pages à 240 × 180 mm, PNG 2835 × 2126 et polices PDF incorporées.')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output', type=Path)
    cli.add_argument('--epreuve', action='store_true')
    cli.add_argument('--compare-png', action='store_true', help='Comparer les PNG à un nouveau rendu Inkscape')
    args = cli.parse_args()
    verify(args.output, args.epreuve, args.compare_png)
