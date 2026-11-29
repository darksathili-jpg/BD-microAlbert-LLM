"""Construire le lecteur statique et ses exemples à partir des sources du pilote."""
import argparse
import html
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
PILOTE = ROOT / "10_livraison/pilote"
ALBUM = ROOT / "10_livraison/album"


def lire(chemin):
    return json.loads((ROOT / chemin).read_text(encoding="utf-8"))


def ajouter_album(sortie, pages, exemples):
    sys.path.insert(0, str(ROOT / "07_moteur_assemblage"))
    from donnees_album import lignes_calque

    dossier = sortie / "album"
    dossier.mkdir(exist_ok=True)
    shutil.copy2(ALBUM / "MicroAlbert-Volume-SNT.pdf", dossier)
    options = []
    for plan in pages:
        n = plan["page"]
        source = PILOTE if 9 <= n <= 12 else ALBUM
        filename = f"P{n:02}.png"
        shutil.copy2(source / filename, dossier)
        plan["image"] = f"album/{filename}"
        titre = html.escape(plan["title"])
        if n % 4 == 1:
            options.append(f'<optgroup label="{plan["chapter"]:02} · {html.escape(plan["chapter_title"])}">')
        options.append(f'<option value="{n:02}">{n:02} · {titre}</option>')
        if n % 4 == 0:
            options.append('</optgroup>')
        if source == ALBUM:
            for case in plan["panels"]:
                case["description"] = " ".join(lignes_calque(case["id"], exemples))
    index = sortie / "index.html"
    text = index.read_text(encoding="utf-8")
    debut = text.index('<select id="page">') + len('<select id="page">')
    fin = text.index('</select>', debut)
    text = text[:debut] + "".join(options) + text[fin:]
    text = text.replace("pilote/P09.png", "album/P01.png")
    text = text.replace("pilote/MicroAlbert-Chapitre-03.pdf", "album/MicroAlbert-Volume-SNT.pdf")
    text = text.replace("PDF du chapitre", "PDF de l’album").replace("Planche 09. L’usine TOKEN", "Planche 01. La question impossible")
    text = text.replace("<h1>L’usine à tokens</h1>", "<h1>Voyage au cœur d’un LLM</h1>")
    text = text.replace("MicroAlbert — L’usine à tokens", "MicroAlbert — Voyage au cœur d’un LLM")
    index.write_text(text, encoding="utf-8")


def main(sortie, album=False):
    sortie.mkdir(parents=True, exist_ok=True)
    for fichier in ("index.html", "style.css", "lecteur.js", "comparatif.html"):
        shutil.copy2(ROOT / "site" / fichier, sortie)
    images = sortie / "pilote"
    images.mkdir(exist_ok=True)
    for fichier in (*[f"P{n:02}.png" for n in range(9, 13)], "MicroAlbert-Chapitre-03.pdf"):
        shutil.copy2(PILOTE / fichier, images)
    exemples = lire("03_referentiel_scientifique/exemples.json")
    mesure = exemples["tokenisation_gpt2"]
    assert mesure["texte_decode"] == mesure["texte_original"] == exemples["question"]
    scenario = lire("05_storyboard/planches.json")
    pages = scenario if album else scenario[8:12]
    tokens = mesure["tokens"]
    affiche = [t["texte"].replace(" ", "␠") for t in tokens]
    ids = [t["id"] for t in tokens]
    dernier = mesure["trace_fusions"]["etapes"][-1]
    descriptions = {
        "P09C3": "Corpus fictif : la paire a + b apparaît deux fois, la paire a + c une fois. La presse réunit a et b en ab.",
        "P10C3": f'{mesure["nombre_tokens"]} tokens mesurés avec GPT-2 : ' + " | ".join(affiche)
                  + ". ␠ représente un espace.",
        "P10C4": "Dernière fusion mesurée : "
                  + f'{dernier["gauche"]} + {dernier["droite"]} → {dernier["fusion"]}'.replace(" ", "␠")
                    .replace("␠+␠", " + ").replace("␠→␠", " → ")
                  + ". Deux tokens restent : " + " | ".join(x.replace(" ", "␠") for x in dernier["etat"]) + ".",
        "P11C3": "Couples GPT-2, dans l’ordre : " + ", ".join(
            f"{texte} → {token['id']}" for texte, token in zip(affiche, tokens)
        ) + ".",
        "P12C3": ", ".join(map(str, ids)) + " → " + mesure["texte_decode"],
    }
    for page in pages:
        for case in page["panels"]:
            case["description"] = descriptions.get(case["id"], "")
    if album:
        ajouter_album(sortie, pages, exemples)
    donnees = json.dumps({"pages": pages, "examples": exemples}, ensure_ascii=False)
    (sortie / "donnees.js").write_text("const MICROALBERT = " + donnees + ";\n", encoding="utf-8")
    guide = (ROOT / "site/guide.html").read_text(encoding="utf-8")
    guide = guide.replace("@@QUESTION@@", html.escape(exemples["question"]))
    guide = guide.replace("@@QUESTION_IDS@@", ", ".join(map(str, ids)))
    guide = guide.replace("@@VERSION@@", html.escape(mesure["version"]))
    (sortie / "guide.html").write_text(guide, encoding="utf-8")
    essais = sortie / "essais"
    essais.mkdir(exist_ok=True)
    for fichier in ("Comparatif-P09.jpg", "COMPARATIF.md"):
        shutil.copy2(ROOT / "docs/comparatif-P09" / fichier, essais)
    (sortie / ".nojekyll").touch()


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("sortie", type=Path)
    cli.add_argument("--album", action="store_true")
    args = cli.parse_args()
    main(args.sortie, args.album)
