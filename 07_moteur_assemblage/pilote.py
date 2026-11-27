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


def surface_text(x, y, angle, lines, size, *, color="#e3fbff", bezel=False):
    """Lettrage posé sur une surface déjà dessinée, en coordonnées de case."""
    out = [f'<g transform="translate({x},{y}) rotate({angle})">']
    if bezel:
        w = round(max(width(line, size + 1) for line in lines)) + 24
        out.append(rect(-w / 2, -size * .75, w, size * 1.55, '#123453', 8, '#46b9e6', 2))
    line_height = size + 8
    for i, line in enumerate(lines):
        baseline = size * .34 + (i - (len(lines) - 1) / 2) * line_height
        out.append(label(0, baseline, line, size, color=color, weight="bold", anchor="middle"))
    return [*out, '</g>']


def inscriptions(panel, data):
    vocab = data["question_vocab"]
    ids = data["question_ids"]
    if panel == "P10C1":
        return surface_text(470, 671, -5, ["TEXTE"], 19, color="#123453")
    if panel == "P10C3":
        return surface_text(590, 460, -1, [data["question_tokens"][0]], 40)
    if panel == "P10C4":
        split = data["question_tokens"].index(" utilise")
        left, right = data["question_tokens"][split:split + 2]
        return [
            *surface_text(525, 483, 4, [left.replace(" ", "␠")], 41, color="#123453"),
            *surface_text(796, 483, 4, [right], 43, color="#123453"),
        ]
    if panel == "P11C2":
        return [
            *surface_text(574, 464, -12, ["En", str(vocab["En"])], 42, color="#122f54"),
            *surface_text(848, 471, 12, ["␠NSI", str(vocab[" NSI"])], 42, color="#122f54"),
        ]
    if panel == "P11C3":
        return [
            *surface_text(614, 269, 0, ["En", str(vocab["En"])], 42),
            *surface_text(895, 269, 0, ["␠NSI", str(vocab[" NSI"])], 42),
        ]
    if panel == "P12C2":
        labels = [" · ".join(map(str, ids[i:i + 4])) for i in (0, 4, 8)]
        return [
            *surface_text(294, 682, -4, [labels[0]], 30, bezel=True),
            *surface_text(587, 723, 0, [labels[1]], 29, bezel=True),
            *surface_text(901, 670, -2, [labels[2]], 30, bezel=True),
        ]
    if panel == "P12C3":
        return surface_text(928, 390, -5, ["DÉCODER"], 34)
    return []


def diagram(page, data):
    if page == 10:
        tokens = [s.replace(" ", "␠") for s in data["question_tokens"]]
        split = tokens.index("␠programmation") + 1
        rows = [tokens[:split], tokens[split:]]
        title_y, first_row, gap = 590, 606, 66
    elif page == 11:
        cards = [f'{t.replace(" ", "␠")} → {data["question_vocab"][t]}' for t in data["question_tokens"]]
        rows = [cards[:5], cards[5:9], cards[9:]]
        title_y, first_row, gap = 554, 568, 57
    elif page == 12:
        ids = data["question_ids"]
        reverse = {i: t for t, i in data["question_vocab"].items()}
        decoded = "".join(reverse[i] for i in ids)
        assert decoded == data["question"]
        first, second = decoded.split(" utilise", 1)
        rows = [[", ".join(map(str, ids))], [first], ["utilise" + second]]
        title_y, first_row, gap = 542, 556, 60
    else:
        return []

    # La façade bleu nuit fait partie du dessin. Ne pas la recouvrir d'un cartouche.
    parts = [label(40, title_y, 'Exemple pédagogique fictif', 36, color=CREAM, weight='bold')]
    for i, row in enumerate(rows):
        x = 40
        y = first_row + i * gap
        for card in row:
            w = round(width(card, 36)) + 24
            if page == 12:
                parts.append(label(x + 13, y + 34, card, 36, color='#e3fbff'))
                parts.append(rect(x, y + 47, 1024, 2, '#3877a8'))
            else:
                parts += [rect(x, y, w, 49, '#d9f7ff', 8, '#63dcff', 2),
                          label(x + 12, y + 36, card, 36)]
            x += w + 8
        assert x <= 1086, (page, row, x)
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
        labels = inscriptions(id_, data)
        if labels:
            parts += [f'<g id="inscriptions-{id_}" inkscape:groupmode="layer" '
                      f'inkscape:label="Inscriptions {id_}">', *labels, '</g>']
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
                transcription.append('  - Exemple pédagogique fictif. ' + ' | '.join(f'{t.replace(" ", "␠")} → {data["question_vocab"][t]}' for t in data["question_tokens"]) + '.')
            elif panel['overlay'] and n == 12:
                transcription.append('  - Exemple pédagogique fictif. ' + str(data["question_ids"]) + ' → « ' + data["question"] + ' ».')
        transcription.append('')
    (args.output / 'TRANSCRIPTION.md').write_text('\n'.join(transcription), encoding='utf-8')


if __name__ == '__main__':
    main()
