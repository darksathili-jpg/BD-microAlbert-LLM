"""Contrôle transversal de sources et inventaire, sans IA ni génération d’images."""
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SVG = "{http://www.w3.org/2000/svg}"
BAD = re.compile(r"\b(?:chien|dort|mange|lait|voiture)\b|\ble chat\b", re.I)


def load(root, path):
    return json.loads((root / path).read_text(encoding="utf-8"))


def norm(text):
    return " ".join(text.split())


def inspect(root):
    sys.path.insert(0, str(root))
    sys.path.insert(0, str(root / "07_moteur_assemblage"))
    from donnees_album import lignes_calque, geometrie_calque
    from science.entrainement_lie import apprentissage
    pages = load(root, "05_storyboard/planches.json")
    data = load(root, "03_referentiel_scientifique/exemples.json")
    errors = []
    inventory = []
    count = 0
    for page in pages:
        n = page["page"]
        chapter = page["chapter"]
        brief = (root / f"06_prompts_imagegen/briefs/P{n:02}.md").read_text(encoding="utf-8")
        scenario = (root / f"04_scenario/chapitre-{chapter:02}.md").read_text(encoding="utf-8")
        pilot = 9 <= n <= 12
        directory = root / "10_livraison" / ("pilote" if pilot else "album")
        name = f"P{n:02}"
        svg, png = directory / f"{name}.svg", directory / f"{name}.png"
        inventory.append({"page": n, "svg": svg.is_file(), "png": png.is_file(),
                          "art": ((directory / "assets" / f"{name}.png").is_file() if not pilot
                                  else all((directory / "assets" / f"{name}C{i}.png").is_file() for i in range(1,5)))})
        svg_tree = ET.parse(svg) if svg.is_file() else None
        for panel in page["panels"]:
            count += 1
            ident = panel["id"]
            # Vérifier dans la section de la case, pas seulement ailleurs dans le document.
            for content, prefix, suffix in ((brief, f"## {ident}\n", "\n## "),
                                            (scenario, f"- **{ident} — ", "\n- **")):
                if prefix not in content:
                    errors.append(f"{ident}: section absente")
                    continue
                section = content.split(prefix, 1)[1].split(suffix, 1)[0]
                for field in ("text", "action", "overlay"):
                    if panel[field] and norm(panel[field]) not in norm(section):
                        errors.append(f"{ident}: divergence {field}")
            if n != 2 and BAD.search(" ".join(panel[k] for k in ("text", "action", "overlay"))):
                errors.append(f"{ident}: ancien exemple hors fil rouge")
            if not pilot:
                items = lignes_calque(ident, data)
                if panel["overlay"] and not items:
                    errors.append(f"{ident}: calque absent")
                if BAD.search(" ".join(items)):
                    errors.append(f"{ident}: ancien exemple dans le calque")
            if svg_tree is not None:
                group = svg_tree.find(f".//{SVG}g[@id='dialogue-{ident}']")
                words = [] if group is None else ["".join(node.itertext()) for node in group.iter(SVG+"text")]
                if norm(" ".join(words)) != norm(panel["text"]):
                    errors.append(f"{ident}: export SVG obsolète")
    if geometrie_calque("P33C3", data) is not None:
        errors.append("P33: ancien graphique indépendant")
    expected = [(s["iteration"], s["loss"]) for s in apprentissage(data)["states"]]
    graph = geometrie_calque("P35C3", data)
    if graph != {"type": "loss_iterations", "points": expected}:
        errors.append("P35: courbe différente de la trace de l’entraînement")
    return {"pages": len(pages), "cases": count, "briefs": len(pages),
            "exports_svg_png": sum(row["svg"] and row["png"] for row in inventory),
            "inventory": inventory, "errors": errors,
            "limits": "Sources et textes SVG seulement. Ne certifie ni pixels, ni qualité artistique, ni compréhension élève."}


if __name__ == "__main__":
    report = inspect(ROOT)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if report["errors"]:
        raise SystemExit(1)
