"""Construire le lecteur statique et ses exemples à partir des sources du pilote."""
import html
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
PILOTE = ROOT / "10_livraison/pilote"


def lire(chemin):
    return json.loads((ROOT / chemin).read_text(encoding="utf-8"))


def main(sortie):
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
    pages = lire("05_storyboard/planches.json")[8:12]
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
    main(Path(sys.argv[1]))
