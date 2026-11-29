"""Assembler les planches postérieures à la validation du pilote."""
import argparse
import json
from pathlib import Path

from PIL import Image

from donnees_album import geometrie_calque, lignes_calque
from pilote import BLACK, CREAM, label, load, rect, wrap, width

CASE_W, CASE_H = 1106, 774
SVG_HEADER = (
    '<svg xmlns="http://www.w3.org/2000/svg" '
    'xmlns:xlink="http://www.w3.org/1999/xlink" '
    'xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
    'width="240mm" height="180mm" viewBox="0 0 2400 1800">'
)


def image_layer(case, filename, source_bounds):
    x, y, w, h = source_bounds
    return [
        f'<clipPath id="clip-{case}"><rect width="{CASE_W}" height="{CASE_H}"/></clipPath>',
        f'<g id="art-{case}" inkscape:groupmode="layer" inkscape:label="Illustration {case}" '
        f'clip-path="url(#clip-{case})">',
        f'<svg width="{CASE_W}" height="{CASE_H}" viewBox="{x} {y} {w} {h}" '
        'preserveAspectRatio="xMidYMid slice" overflow="hidden">',
        f'<image width="{filename[1]}" height="{filename[2]}" xlink:href="assets/{filename[0]}"/>',
        '</svg></g>',
    ]


def balloon(case, text, pos, screen):
    x, y = pos.get("bubble", [34, 22])
    size = 40
    lines = wrap(text, size, pos.get("width", 797))
    w = round(max(width(line, size) for line in lines)) + 58
    h = 47 * len(lines) + 31
    if x < 12 or y < 12 or x+w > CASE_W-12 or y+h > CASE_H-15:
        raise ValueError(f"{case} : bulle hors cadre")
    fill = '#dff8ff' if screen else CREAM
    parts = [
        f'<g id="dialogue-{case}" inkscape:groupmode="layer" inkscape:label="Dialogue {case}">',
        rect(x, y, w, h, fill, 13 if screen else 27, BLACK, 4),
    ]
    if not screen:
        tx, ty = pos.get("tip", [x+160, y+h+57])
        if y+26 < ty < y+h-26 and (tx < x or tx > x+w):
            base_x = x + 2 if tx < x else x+w-2
            a, b = (base_x, ty-17), (base_x, ty+17)
        else:
            base_y = y+2 if ty < y else y+h-2
            tx_base = max(x+33, min(x+w-33, tx))
            a, b = (tx_base-18, base_y), (tx_base+18, base_y)
        parts.append(f'<path d="M {a[0]} {a[1]} L {tx} {ty} L {b[0]} {b[1]}" '
                     f'fill="{fill}" stroke="{BLACK}" stroke-width="4" stroke-linejoin="round"/>')
    parts += [label(x+29, y+45+i*47, line, size) for i, line in enumerate(lines)]
    return [*parts, '</g>']


def plot(data, x, y, w, h):
    """Intégrer des points ou des pixels aux consoles, sans texte redondant."""
    if data["type"] == "pixels_rvb":
        tile = min(w, h) / 3
        pieces = []
        for row, pixels in enumerate(data["pixels"]):
            for col, (r, g, b) in enumerate(pixels):
                stroke = "#ffde59" if (row, col) == data["pixel_central"] else "#0c2546"
                sw = 4 if (row, col) == data["pixel_central"] else 1
                pieces.append(rect(x+col*tile, y+row*tile, tile, tile, f"#{r:02x}{g:02x}{b:02x}", 0, stroke, sw))
        return pieces

    left, bottom = x+15, y+h-13
    if data["type"] == "carte_xy":
        points = data["points"]
        scale = min((w-28)/9, (h-26)/3)
        pieces = [f'<path d="M {left} {y+10} V {bottom} H {x+w-3}" fill="none" stroke="#8fbdde" stroke-width="2"/>']
        for grid_x in range(9):
            for grid_y in range(3):
                pieces.append(f'<circle cx="{left+grid_x*scale}" cy="{bottom-grid_y*scale}" r="1.7" fill="#8fbdde"/>')
        for i, (_, px, py) in enumerate(points):
            color = ("#ffdf7c", "#9bf3ff", "#e4afff")[i]
            pieces.append(f'<circle cx="{left+px*scale}" cy="{bottom-py*scale}" r="6" fill="{color}"/>')
        return pieces

    if data["type"] == "loss_iterations":
        values = data["points"]
        last = max(i for i, _ in values)
        maximum = max(loss for _, loss in values)
        top = y + 35
        right = x + w - 5
        baseline = bottom - 23
        def point(i, loss):
            return left + i / max(last, 1) * (right-left), baseline-loss/max(maximum, 1e-12)*(baseline-top)
        points = [point(i, loss) for i, loss in values]
        return [
            label(left, y+23, "Perte", 24, color="#e8f9ff"),
            f'<path d="M {left} {top} V {baseline} H {right}" fill="none" stroke="#8fbdde" stroke-width="2"/>',
            '<polyline points="' + " ".join(f"{px:.1f},{py:.1f}" for px,py in points) + '" fill="none" stroke="#83e8fa" stroke-width="4"/>',
            *[f'<circle cx="{px}" cy="{py}" r="4" fill="#ffdf7c"/>' for px,py in points],
            label(left, bottom+2, "0", 21, color="#e8f9ff"),
            label(right, bottom+2, str(last), 21, color="#e8f9ff", anchor="end"),
        ]
    raise ValueError(f"Type de graphique inconnu : {data['type']}")


def science_layer(case, items, position, geometry):
    if not items:
        return []
    size = 31 if len(items) > 6 else 36
    x, y, w = position.get("science", [23, 0, 1060])
    graph_w = 225 if geometry else 0
    lines = [line for item in items for line in wrap(item, size, w-55-graph_w)]
    step = size + 8
    h = max(138 if geometry else 0, step*len(lines)+30)
    if y == 0:
        y = CASE_H - h - 23
    if y < 12 or y+h > CASE_H-10:
        raise ValueError(f"{case} : calque hors cadre")
    panel = [
        f'<g id="diagramme-{case}" inkscape:groupmode="layer" inkscape:label="Données {case}">',
        rect(x, y, w, h, '#0c2546', 12, '#57dafe', 3),
    ]
    panel.extend(label(x+25, y+size+5+step*i, line, size, color='#e8f9ff') for i, line in enumerate(lines))
    if geometry:
        panel.extend(plot(geometry, x+w-graph_w+10, y+13, graph_w-28, h-26))
    return [*panel, '</g>']


def compose(page, examples, destination, positions):
    number = page["page"]
    name = f"P{number:02}"
    source = destination / "assets" / f"{name}.png"
    with Image.open(source) as art:
        w, h = art.size
        art.verify()
    filename = (source.name, w, h)
    title_size = 70
    while width(page["title"], title_size) > 1720:
        title_size -= 2
    parts = [
        SVG_HEADER, rect(0, 0, 2400, 1800, '#fffdf6'),
        label(80, 104, page["title"], title_size, weight="bold"),
        label(2320, 100, f'CHAPITRE {page["chapter"]} · {number:02}', 39, weight="bold", anchor="end"),
    ]
    transcript = [f'## {number:02} — {page["title"]}', ""]
    for i, panel in enumerate(page["panels"]):
        case = panel["id"]
        col, row = i % 2, i // 2
        position = positions.get(case, {})
        bounds = position.get("crop", [col*w//2+4, row*h//2+4, w//2-8, h//2-8])
        parts.append(f'<g id="{case}" transform="translate({80+col*1134},{143+row*799})">')
        parts += image_layer(case, filename, bounds)
        parts.append(rect(0, 0, CASE_W, CASE_H, "none", 0, BLACK, 5))
        parts += balloon(case, panel["text"], position, panel["speaker"].startswith("Une réponse"))
        items = lignes_calque(case, examples)
        if panel["overlay"] and not items:
            raise ValueError(f"{case} : calque scientifique manquant")
        elements = science_layer(case, items, position, geometrie_calque(case, examples))
        parts += [*elements, '</g>']
        transcript += [f'- **{panel["speaker"].strip()}** — {panel["text"]}']
        if items:
            transcript += ['  - ' + ' '.join(items)]
    (destination / f"{name}.svg").write_text("\n".join([*parts, '</svg>'])+"\n", encoding="utf-8")
    (destination / f"{name}.md").write_text("\n".join(transcript)+"\n", encoding="utf-8")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("destination", type=Path)
    cli.add_argument("pages", type=int, nargs="+")
    args = cli.parse_args()
    status = load("production/status.json")
    if status.get("production_paused") and any(n not in (7, 8) for n in args.pages):
        cli.error("Production suspendue par le propriétaire. Seules les réparations locales P07/P08 sans IA sont autorisées.")
    storyboard = load("05_storyboard/planches.json")
    examples = load("03_referentiel_scientifique/exemples.json")
    placements = args.destination / "placements.json"
    positions = json.loads(placements.read_text()) if placements.is_file() else {}
    for n in args.pages:
        if not 1 <= n <= len(storyboard) or 9 <= n <= 12:
            cli.error(f"Numéro hors production de l’album : {n}")
        compose(storyboard[n-1], examples, args.destination, positions)


if __name__ == "__main__":
    main()
