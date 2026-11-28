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


def visible(texte):
    return texte.replace(" ", "␠")


def inscriptions(panel, data):
    mesure = data["tokenisation_gpt2"]
    tokens = mesure["tokens"]
    if panel == "P09C3":
        fusion = data["apprentissage_bpe_jouet"]["fusion"]
        gauche, droite = fusion["unites"]
        return [
            *surface_text(475, 451, -3, [gauche], 46, color="#123453"),
            *surface_text(607, 451, -3, [droite], 46, color="#123453"),
            *surface_text(928, 451, 2, [fusion["resultat"]], 46, color="#123453"),
        ]
    if panel == "P10C1":
        return surface_text(470, 671, -5, ["TEXTE"], 19, color="#123453")
    if panel == "P10C3":
        return surface_text(590, 460, -1, [visible(tokens[0]["texte"])], 40)
    if panel == "P10C4":
        fusion = mesure["trace_fusions"]["etapes"][-1]
        left, right = visible(fusion["gauche"]), visible(fusion["droite"])
        result = "→ " + " | ".join(visible(part) for part in fusion["etat"])
        return [
            *surface_text(525, 483, 4, [left], 43, color="#123453"),
            *surface_text(796, 483, 4, [right], 43, color="#123453"),
            *surface_text(800, 650, -21, [result], 36, bezel=True),
        ]
    if panel in ("P11C2", "P11C3"):
        if panel == "P11C2":
            coords = [(574, 464, -12), (848, 471, 12)]
            color = "#122f54"
            cards = tokens[:2]
        else:
            coords = [(614, 298, 0), (895, 298, 0)]
            cards = [token for token in tokens if token["texte"] == "-"]
            color = "#e3fbff"
        parts = []
        for token, (x, y, angle) in zip(cards, coords):
            parts.extend(surface_text(x, y, angle, [visible(token["texte"]), str(token["id"])], 39, color=color))
        return parts
    if panel == "P12C2":
        ranges = [f'{row[0]["position"]}–{row[-1]["position"]}' for row in token_rows(tokens)]
        return [
            *surface_text(294, 682, -4, [ranges[0]], 36, bezel=True),
            *surface_text(587, 723, 0, [ranges[1]], 34, bezel=True),
            *surface_text(901, 670, -2, [ranges[2]], 36, bezel=True),
        ]
    if panel == "P12C3":
        return surface_text(928, 390, -5, ["DÉCODER"], 34)
    return []


def token_rows(tokens):
    return [tokens[i:i + 7] for i in range(0, len(tokens), 7)]


def diagram(page, data):
    mesure = data["tokenisation_gpt2"]
    tokens = mesure["tokens"]
    if page == 9:
        demo = data["apprentissage_bpe_jouet"]
        parts = [label(45, 655, "Apprentissage BPE · corpus fictif", 37, color=CREAM, weight="bold")]
        for i, pair in enumerate(demo["paires"]):
            text = " + ".join(pair["unites"]) + f' : {pair["effectif"]}'
            x = 45 + i * 265
            parts += [rect(x, 677, 228, 60, "#d9f7ff", 10), label(x + 24, 720, text, 39)]
        return parts
    if page in (10, 11):
        parts = [label(40, 586 if page == 10 else 553,
                       f'GPT-2 · {len(tokens)} tokens mesurés' if page == 10 else 'GPT-2 · morceaux et identifiants', 36, color=CREAM, weight="bold")]
        for i, row in enumerate(token_rows(tokens)):
            x = 40
            y = (598 + i * 51) if page == 10 else (561 + i * 67)
            for token in row:
                text = visible(token["texte"])
                token_id = str(token["id"])
                w = round(max(width(text, 36), width(token_id, 32) if page == 11 else 0)) + 31
                fill = "#d9f7ff"
                if page == 10 and token["texte"] in (" program", "m", "ation"):
                    fill = "#ffe3a0"
                elif page == 10 and token["texte"] in mesure["trace_fusions"]["etapes"][-1]["etat"]:
                    fill = "#c9f1d8"
                parts.append(rect(x, y, w, 44 if page == 10 else 61, fill, 7, "#63dcff", 2))
                parts.append(label(x + w / 2, y + (34 if page == 10 else 27), text, 36, anchor="middle"))
                if page == 11:
                    parts.append(label(x + w / 2, y + 53, token_id, 32, color="#215588", anchor="middle"))
                x += w + 11
            assert x <= 1092, (page, i, x)
        return parts
    if page == 12:
        ids = [str(t["id"]) for t in tokens]
        first, second = mesure["texte_decode"].split(" utilise", 1)
        rows = [", ".join(ids[:11]), ", ".join(ids[11:]), first, "utilise" + second]
        parts = [label(40, 538, "GPT-2 · identifiants et texte décodé", 36, color=CREAM, weight="bold")]
        for i, row in enumerate(rows):
            y = 578 + i * 46
            assert width(row, 33) <= 1024
            parts += [label(53, y, row, 33, color="#e3fbff"), rect(40, y + 12, 1024, 2, "#3877a8")]
        return parts
    return []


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
    assert data['tokenisation_gpt2']['texte_decode'] == data['question']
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
            mesure = data["tokenisation_gpt2"]
            records = mesure["tokens"]
            case = panel["id"]
            if case == "P09C3":
                demo = data["apprentissage_bpe_jouet"]
                counts = ", ".join(" + ".join(p["unites"]) + f' : {p["effectif"]}' for p in demo["paires"])
                winner = demo["fusion"]
                transcription.append('  - Corpus fictif d’apprentissage : ' + counts + '. '
                                     + " + ".join(winner["unites"]) + " → " + winner["resultat"] + ".")
            elif case == "P10C3":
                transcription.append(f'  - {mesure["nombre_tokens"]} tokens GPT-2 mesurés : '
                                     + ' | '.join(visible(t["texte"]) for t in records) + '. ␠ représente un espace.')
            elif case == "P10C4":
                step = mesure["trace_fusions"]["etapes"][-1]
                transcription.append('  - Fusion mesurée : ' + visible(step["gauche"]) + " + "
                                     + visible(step["droite"]) + " → " + visible(step["fusion"])
                                     + ". Puis restent " + " | ".join(map(visible, step["etat"])) + ".")
            elif case == "P11C3":
                transcription.append('  - Couples GPT-2 : ' + ' | '.join(
                    f'{visible(t["texte"])} → {t["id"]}' for t in records) + '.')
            elif case == "P12C3":
                transcription.append('  - ' + ', '.join(str(t["id"]) for t in records)
                                     + ' → « ' + mesure["texte_decode"] + ' ».')
        transcription.append('')
    (args.output / 'TRANSCRIPTION.md').write_text('\n'.join(transcription), encoding='utf-8')


if __name__ == '__main__':
    main()
