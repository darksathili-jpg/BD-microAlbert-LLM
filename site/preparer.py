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
    assert "".join(exemples["question_tokens"]) == exemples["question"]
    pages = lire("05_storyboard/planches.json")[8:12]
    vocab = exemples["toy_vocab"]
    descriptions = {
        "P10C3": "Exemple pédagogique fictif, dans l’ordre : " + " | ".join(
            carte.replace(" ", "␠") for carte in exemples["question_tokens"]
        ) + ". ␠ représente un espace.",
        "P11C3": "Exemple pédagogique fictif. " + ", ".join(
            f"{token.strip() or 'espace'} → {identifiant}" for token, identifiant in vocab.items()
        ) + ".",
        "P12C3": "Exemple pédagogique fictif. " + " ; ".join(
            f'{vocab["le"]}, {vocab[" "]}, {vocab[nom]} → le {nom}' for nom in ("chat", "chien")
        ) + ".",
    }
    for page in pages:
        for case in page["panels"]:
            case["description"] = descriptions.get(case["id"], "")
    donnees = json.dumps({"pages": pages, "examples": exemples}, ensure_ascii=False)
    (sortie / "donnees.js").write_text("const MICROALBERT = " + donnees + ";\n", encoding="utf-8")
    guide = (ROOT / "site/guide.html").read_text(encoding="utf-8")
    guide = guide.replace("@@QUESTION@@", html.escape(exemples["question"]))
    for animal in ("chat", "chien"):
        code = ", ".join(str(vocab[token]) for token in ("le", " ", animal))
        guide = guide.replace(f"@@CODE_{animal.upper()}@@", code)
    guide = guide.replace("@@CODE_ESPACE@@", str(vocab[" "]))
    (sortie / "guide.html").write_text(guide, encoding="utf-8")
    essais = sortie / "essais"
    essais.mkdir(exist_ok=True)
    for fichier in ("A-P09.png", "C-P09.png", "COMPARATIF.md"):
        shutil.copy2(ROOT / "docs/comparatif-P09" / fichier, essais)
    (sortie / ".nojekyll").touch()


if __name__ == "__main__":
    main(Path(sys.argv[1]))
