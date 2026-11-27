"""Construire le lecteur statique et ses exemples à partir des sources du pilote."""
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
    for fichier in ("index.html", "style.css", "lecteur.js", "guide.html"):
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
    (sortie / "donnees.json").write_text(
        json.dumps({"pages": pages, "examples": exemples}, ensure_ascii=False), encoding="utf-8"
    )
    (sortie / ".nojekyll").touch()


if __name__ == "__main__":
    main(Path(sys.argv[1]))
