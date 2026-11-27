"""Vérifier les sorties du pilote avant leur revue graphique manuelle."""
import argparse
import re
import subprocess
import unicodedata
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image

from pilote import load

SVG = '{http://www.w3.org/2000/svg}'
XLINK = '{http://www.w3.org/1999/xlink}'


def run(*args):
    return subprocess.check_output(args, text=True)


def normalize(text):
    return ' '.join(unicodedata.normalize('NFKC', text).split())


def verify(output, draft):
    filename = 'Epreuve-NON-LIVRABLE.pdf' if draft else 'MicroAlbert-Chapitre-03.pdf'
    pdf = str(output / filename)
    info = run('pdfinfo', pdf)
    assert re.search(r'^Pages:\s+4$', info, re.M)
    assert re.search(r'^Page size:\s+680\.315 x 510\.236 pts', info, re.M)
    fonts = run('pdffonts', pdf).splitlines()[2:]
    assert fonts and all(row.split()[-5:-2] == ['yes', 'yes', 'yes'] for row in fonts)
    examples = load('03_referentiel_scientifique/exemples.json')
    assert ''.join(examples['question_tokens']) == examples['question']
    vocab = examples["question_vocab"]
    assert [vocab[t] for t in examples["question_tokens"]] == examples["question_ids"]
    reverse = {i: t for t, i in vocab.items()}
    assert "".join(reverse[i] for i in examples["question_ids"]) == examples["question"]
    for idx, page in enumerate(load('05_storyboard/planches.json')[8:12], start=1):
        name = f"P{page['page']:02}"
        with Image.open(output / f'{name}.png') as bitmap:
            assert bitmap.size == (2835, 2126)
        source = ElementTree.parse(output / f'{name}.svg')
        assert source.getroot().get('viewBox') == '0 0 2400 1800'
        svg_text = ' '.join(t.text or '' for t in source.iter(SVG + 'text'))
        pdf_text = normalize(run('pdftotext', '-f', str(idx), '-l', str(idx), '-raw', pdf, '-'))
        for panel in page['panels']:
            id_ = panel['id']
            act = panel['text']
            assert normalize(act) in normalize(svg_text), id_
            assert normalize(act) in pdf_text, id_
            letter = source.find(f".//{SVG}g[@id='dialogue-{id_}']")
            assert letter is not None, id_
        for item in source.iter(SVG + 'image'):
            assert (output / item.attrib[XLINK + 'href']).is_file()
        if not draft:
            assert len(list(source.iter(SVG + 'image'))) == 4
            assert 'NON LIVRABLE' not in svg_text
        if idx > 1:
            assert 'Exemple pédagogique fictif' in pdf_text
        if idx == 2:
            for token in examples['question_tokens']:
                assert token.replace(' ', '␠') in pdf_text
        if idx == 3:
            for token, identifier in vocab.items():
                assert normalize(f'{token.replace(" ", "␠")} → {identifier}') in pdf_text
        if idx == 4:
            assert normalize(", ".join(map(str, examples["question_ids"]))) in pdf_text
            assert normalize(examples["question"]) in pdf_text
        print(f'{name} OK : dimensions, dialogues, calques, ressources, extraction PDF.')
    print('4 pages à 240 × 180 mm, PNG 2835 × 2126 et polices PDF incorporées.')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output', type=Path)
    cli.add_argument('--epreuve', action='store_true')
    args = cli.parse_args()
    verify(args.output, args.epreuve)
