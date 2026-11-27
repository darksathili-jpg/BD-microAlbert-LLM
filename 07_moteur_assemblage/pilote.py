"""Composer P09–P12 depuis les sources ; art manquant uniquement en mode épreuve."""
import argparse
import html
import json
import re
from pathlib import Path

from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONT_PATH = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FONT = 'DejaVu Sans'
DIALOGUE_SIZE = 41
BLACK = '#151d2b'
CREAM = '#fff7dc'


def load(relative):
    return json.loads((ROOT / relative).read_text())


def escape(value):
    return html.escape(str(value), quote=True)


def rect(x, y, w, h, fill, radius=0, stroke='none', sw=0):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def label(x, y, value, size, *, color=BLACK, weight='normal', anchor='start'):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>')


def width(value, px):
    return ImageFont.truetype(FONT_PATH, px).getlength(value)


def wrap(value, px, available):
    lines = []
    line = ''
    value = re.sub(r' ([:;!?»])', r' \1', value).replace('« ', '« ')
    for word in value.split(' '):
        candidate = f'{line} {word}'.strip()
        if line and width(candidate, px) > available:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    assert all(width(line, px) <= available for line in lines)
    return lines


def diagram(page, data):
    if page == 10:
        tokens = [s.replace(' ', '␠') for s in data['question_tokens']]
        split = tokens.index("␠programmation") + 1
        rows = [tokens[:split], tokens[split:]]
    elif page == 11:
        rows = [[f'{token.strip() or "espace"}  →  {id_}' for token, id_ in data['toy_vocab'].items()]]
    elif page == 12:
        vocab = data['toy_vocab']
        rows = [[f'{vocab["le"]}, {vocab[" "]}, {vocab[noun]}  →  le {noun}']
                for noun in ('chat', 'chien')]
    else:
        return []
    parts = [rect(28, 522, 1050, 222, '#101c38', 20, '#29d9ff', 3),
             label(52, 574, 'Exemple pédagogique fictif', 39, color=CREAM, weight='bold')]
    for i, row in enumerate(rows):
        x = 52
        for card in row:
            w = round(width(card, 37)) + 24
            y = 596 + i * 66
            parts += [rect(x, y, w, 54, '#d9f7ff', 10), label(x + 12, y + 40, card, 37)]
            x += w + 8
        assert x <= 1078
    return parts


def compose(page, data, output, draft, placements):
    n = page['page']
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
             'xmlns:xlink="http://www.w3.org/1999/xlink" width="240mm" height="180mm" viewBox="0 0 2400 1800">',
             rect(0, 0, 2400, 1800, '#fffdf6'),
             label(80, 106, page['title'], 75, weight='bold'),
             label(2320, 72 if n == 9 else 100, f'CHAPITRE 3  ·  {n:02}', 39, weight='bold', anchor='end')]
    if n == 9:
        parts.append(label(2320, 113, 'TOKEN représente le tokeniseur.', 37, anchor='end'))
    for i, panel in enumerate(page['panels']):
        id_ = panel['id']
        x, y = 80 + (i % 2) * 1134, 143 + (i // 2) * 799
        parts += [f'<g id="{id_}" transform="translate({x},{y})">',
                  f'<clipPath id="clip-{id_}"><rect width="1106" height="774" rx="8"/></clipPath>',
                  f'<g id="art-{id_}" inkscape:groupmode="layer" inkscape:label="Illustration {id_}" clip-path="url(#clip-{id_})">']
        asset = output / 'assets' / f'{id_}.png'
        if asset.is_file():
            with Image.open(asset) as art:
                art.verify()
            parts += [f'<image width="1106" height="774" preserveAspectRatio="xMidYMid slice" '
                      f'xlink:href="assets/{id_}.png"/>']
        elif draft:
            parts += [rect(0, 0, 1106, 774, '#e2e8ef'),
                      label(553, 425, 'NON LIVRABLE', 68, weight='bold', anchor='middle'),
                      label(553, 487, f'{id_} · illustration manquante', 42, anchor='middle')]
        else:
            raise FileNotFoundError(asset)
        parts += ['</g>', rect(0, 0, 1106, 774, 'none', 8, BLACK, 5)]
        parts += [f'<g id="dialogue-{id_}" inkscape:groupmode="layer" inkscape:label="Dialogue {id_}">']
        placement = placements.get(id_, {})
        lines = wrap(panel['text'], DIALOGUE_SIZE, placement.get('width', 712))
        bubble_w = round(max(width(line, DIALOGUE_SIZE) for line in lines)) + 76
        bubble_h = 49 * len(lines) + 36
        bx, by = placement.get('bubble', [36, 28])
        tip_x, tip_y = placement.get('tip', [bx + min(160, bubble_w // 2), by + bubble_h + 38])
        assert bx >= 15 and bx + bubble_w <= 1091 and by >= 15 and by + bubble_h <= 759, id_
        base_x = max(bx + 45, min(bx + bubble_w - 45, tip_x))
        if tip_x < bx and tip_y < by + bubble_h:
            base_y = max(by + 35, min(by + bubble_h - 31, tip_y))
            first, last = (bx + 3, base_y - 15), (bx + 3, base_y + 15)
        elif tip_y < by:
            first, last = (base_x - 18, by + 4), (base_x + 18, by + 4)
        else:
            base_y = by + bubble_h - 4
            first, last = (base_x - 18, base_y), (base_x + 18, base_y)
        parts += [rect(bx, by, bubble_w, bubble_h, CREAM, 28, BLACK, 5),
                  f'<path d="M {first[0]} {first[1]} L {tip_x} {tip_y} L {last[0]} {last[1]}" '
                  f'fill="{CREAM}" stroke="{BLACK}" stroke-width="5" stroke-linejoin="round"/>']
        parts += [label(bx+38, by+52+49*j, line, DIALOGUE_SIZE) for j,line in enumerate(lines)]
        parts += ['</g>']
        if i == 2:
            parts += [f'<g id="diagramme-{id_}" inkscape:groupmode="layer" inkscape:label="Diagramme {id_}">', *diagram(n, data), '</g>']
        parts += ['</g>']
    parts += ['</svg>']
    (output / f'P{n:02}.svg').write_text('\n'.join(parts) + '\n', encoding='utf-8')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output', type=Path)
    cli.add_argument('--epreuve', action='store_true')
    args = cli.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    data = load('03_referentiel_scientifique/exemples.json')
    assert ''.join(data['question_tokens']) == data['question']
    placements_file = args.output / 'placements.json'
    placements = json.loads(placements_file.read_text()) if placements_file.exists() else {}
    pages = load('05_storyboard/planches.json')[8:12]
    transcription = ['# L’usine à tokens — transcription', '',
        'Le petit robot TOKEN représente le tokeniseur dans cette histoire.', '']
    for page in pages:
        compose(page, data, args.output, args.epreuve, placements)
        transcription += [f"## {page['page']:02} — {page['title']}", '']
        for panel in page['panels']:
            transcription.append(f"- **{panel['speaker']}** — {panel['text']}")
            n = page['page']
            if panel['overlay'] and n == 10:
                tokens = [token.replace(' ', '␠') for token in data['question_tokens']]
                transcription.append('  - Exemple pédagogique fictif. Cartes dans l’ordre : ' +
                                     ' | '.join(tokens) + '. ␠ représente un espace.')
            elif panel['overlay'] and n == 11:
                transcription.append('  - Exemple pédagogique fictif. « le » → 1, espace → 2, « chat » → 3, « chien » → 4.')
            elif panel['overlay'] and n == 12:
                transcription.append('  - Exemple pédagogique fictif. 1, 2, 3 → « le chat ». 1, 2, 4 → « le chien ».')
        transcription.append('')
    (args.output / 'TRANSCRIPTION.md').write_text('\n'.join(transcription), encoding='utf-8')


if __name__ == '__main__':
    main()
