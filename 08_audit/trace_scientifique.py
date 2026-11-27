"""Rejouer et contrôler la démonstration, sans prétendre exécuter un LLM."""
from fractions import Fraction
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
QUESTION = "En NSI, quel langage de programmation utilise-t-on principalement ?"
ANSWER = "En NSI, on utilise principalement le langage Python."
SVG = "{http://www.w3.org/2000/svg}"


def load(root, relative):
    return json.loads((root / relative).read_text(encoding="utf-8"))


def replay(fixture):
    """Estimation empirique par contexte, avec choix glouton et arrêt explicite."""
    prefix = fixture["prefix"]
    steps = []
    for counts in fixture["continuation_counts"]:
        if not counts or any(type(n) is not int or n <= 0 for n in counts.values()):
            raise ValueError("Effectifs strictement positifs requis")
        total = sum(counts.values())
        probabilities = {token: Fraction(n, total) for token, n in counts.items()}
        selected = max(probabilities, key=probabilities.get)
        steps.append({"prefix": prefix, "distribution": {
            token: float(probability) for token, probability in probabilities.items()
        }, "selected": selected})
        prefix += selected
    return steps, prefix


def normalize(text):
    return re.sub(r"\s+", " ", text).strip()


def evaluate(root):
    data = load(root, "03_referentiel_scientifique/exemples.json")
    storyboard = load(root, "05_storyboard/planches.json")
    issues = []
    if data["question"] != QUESTION or "".join(data["question_tokens"]) != QUESTION:
        issues.append("TOKEN_RECONSTRUCTION")
    if data["causal_mask"] != [[int(j <= i) for j in range(4)] for i in range(4)]:
        issues.append("CAUSAL_MASK")
    steps, answer = replay(data["generation_fixture"])
    if answer != ANSWER or data["answer"] != ANSWER or steps != data["generation"]:
        issues.append("GENERATION")

    panels = {panel["id"]: panel for page in storyboard for panel in page["panels"]}
    anchors = {
        "P01C1": QUESTION, "P01C3": ANSWER, "P10C1": f"Voici « {QUESTION} »",
        "P37C1": QUESTION, "P38C1": f"Le début de réponse déjà généré est « {steps[0]['prefix']} » !",
        "P40C1": f"La réponse affichée est « {ANSWER} »",
    }
    first, second = steps
    first_labels = [
        f'{token.replace(" ", "␠")} {p:.0%}'.replace("%", " %")
        for token, p in first["distribution"].items()
    ]
    second_labels = [
        f'{token.replace(" ", "␠")} ({p:.0%})'.replace("%", " %")
        for token, p in second["distribution"].items()
    ]
    overlay_drift = (
        first["prefix"] not in panels["P38C3"]["overlay"]
        or any(label not in panels["P38C3"]["overlay"] for label in first_labels)
        or any(label not in panels["P39C3"]["overlay"] for label in second_labels)
    )
    drift = any(panels[k]["text"] != expected for k, expected in anchors.items())
    for page in storyboard[8:12]:
        svg = ET.parse(root / f"10_livraison/pilote/P{page['page']:02}.svg")
        if page["page"] == 10:
            diagram = svg.find(f".//{SVG}g[@id='diagramme-P10C3']")
            cards = [] if diagram is None else ["".join(t.itertext()) for t in diagram.iter(SVG + "text")]
            overlay_drift |= cards[1:] != [token.replace(" ", "␠") for token in data["question_tokens"]]
        for panel in page["panels"]:
            bubble = svg.find(f".//{SVG}g[@id='dialogue-{panel['id']}']")
            words = [] if bubble is None else ["".join(t.itertext()) for t in bubble.iter(SVG + "text")]
            drift |= normalize(" ".join(words)) != normalize(panel["text"])
    if drift:
        issues.append("DIALOGUE")
    if overlay_drift:
        issues.append("OVERLAY")
    return issues


if __name__ == "__main__":
    data = load(ROOT, "03_referentiel_scientifique/exemples.json")
    steps, answer = replay(data["generation_fixture"])
    print(json.dumps({"question": data["question"], "cartes": data["question_tokens"],
                      "modele": data["generation_fixture"], "trace": steps, "resultat": answer},
                     ensure_ascii=False, indent=2))
    problems = evaluate(ROOT)
    if problems:
        raise SystemExit(", ".join(problems))
