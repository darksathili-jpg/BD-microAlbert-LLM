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
GPT2_IDS = [
    4834, 10896, 40, 11, 627, 417, 42392, 496, 390, 1430, 76,
    341, 7736, 786, 12, 83, 12, 261, 10033, 972, 5633,
]


def display_token(token):
    return token.replace(" ", "␠")


def layer_text(svg, element_id):
    group = svg.find(f".//{SVG}g[@id='{element_id}']")
    if group is None:
        return []
    return ["".join(element.itertext()) for element in group.iter(SVG + "text")]


def gpt2_diagram_rows(page_number, fixture):
    """Contenu éditable attendu dans les calques techniques du chapitre."""
    tokens = fixture["tokens"]
    if page_number == 10:
        return [display_token(token["texte"]) for token in tokens]
    if page_number == 11:
        return [
            part for token in tokens for part in (display_token(token["texte"]), str(token["id"]))
        ]
    if page_number == 12:
        ids = [str(token["id"]) for token in tokens]
        first, separator, rest = fixture["texte_decode"].partition(" utilise")
        return [", ".join(ids[:11]), ", ".join(ids[11:]), first, separator.lstrip() + rest]
    raise ValueError(f"Planche sans calque détaillé GPT-2 : {page_number}")



def scientific_layers(page_number, data):
    """Associer les calques scientifiques aux lignes attendues, dans l’ordre."""
    fixture = data["tokenisation_gpt2"]
    tokens = fixture["tokens"]
    if page_number == 9:
        toy = data["apprentissage_bpe_jouet"]
        fusion = toy["fusion"]
        return {
            "inscriptions-P09C3": [*fusion["unites"], fusion["resultat"]],
            "diagramme-P09C3": [
                "Apprentissage BPE · corpus fictif",
                *(f'{" + ".join(pair["unites"])} : {pair["effectif"]}' for pair in toy["paires"]),
            ],
        }

    title = {
        10: f'GPT-2 · {len(tokens)} tokens mesurés',
        11: "GPT-2 · morceaux et identifiants",
        12: "GPT-2 · identifiants et texte décodé",
    }[page_number]
    layers = {f"diagramme-P{page_number:02d}C3": [title, *gpt2_diagram_rows(page_number, fixture)]}
    if page_number == 10:
        step = fixture["trace_fusions"]["etapes"][-1]
        result = " | ".join(display_token(part) for part in step["etat"])
        layers["inscriptions-P10C4"] = [
            display_token(step["gauche"]), display_token(step["droite"]), "→ " + result
        ]
    elif page_number == 11:
        layers["inscriptions-P11C2"] = [
            part for token in tokens[:2] for part in (display_token(token["texte"]), str(token["id"]))
        ]
        layers["inscriptions-P11C3"] = [
            part for token in tokens if token["texte"] == "-"
            for part in (token["texte"], str(token["id"]))
        ]
    elif page_number == 12:
        layers["inscriptions-P12C2"] = [
            f'{tokens[i]["position"]}–{tokens[i + 6]["position"]}' for i in range(0, 21, 7)
        ]
    return layers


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
    fixture = data["tokenisation_gpt2"]
    tokens = fixture["tokens"]
    token_text = "".join(token["texte"] for token in tokens)
    token_bytes = b"".join(bytes(token["octets"]) for token in tokens)
    if not (
        data["question"] == fixture["texte_original"] == fixture["texte_decode"] == token_text == QUESTION
        and token_bytes == QUESTION.encode("utf-8")
        and all(bytes(token["octets"]) == token["texte"].encode("utf-8") for token in tokens)
    ):
        issues.append("TOKEN_RECONSTRUCTION")
    if (
        [token["id"] for token in tokens] != GPT2_IDS
        or fixture["nombre_tokens"] != len(tokens)
        or fixture["tokeniseur"] != "gpt2"
        or fixture["bibliotheque"] != "tiktoken"
        or fixture["version"] != "0.12.0"
    ):
        issues.append("QUESTION_IDS")
    if [token["position"] for token in tokens] != list(range(len(tokens))):
        issues.append("QUESTION_POSITIONS")
    trace = fixture["trace_fusions"]
    if (
        trace["fragment"] != " utilise"
        or trace["ids"] != [7736, 786]
        or [step["rang"] for step in trace["etapes"]] != [271, 315, 346, 786, 3384, 7736]
        or trace["etapes"][-1]["etat"] != [" util", "ise"]
    ):
        issues.append("BPE_TRACE")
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
        number = page["page"]
        for group_id, expected_rows in scientific_layers(number, data).items():
            if layer_text(svg, group_id) != expected_rows:
                issue = "BPE_OVERLAY" if number == 9 or group_id == "inscriptions-P10C4" else "QUESTION_CONTINUITY"
                issues.append(f"{issue}_P{number}")
        if number in (10, 11, 12):
            if re.search(r"\b(?:chat|chien)\b", " ".join(svg.getroot().itertext()), re.I):
                issues.append(f"OFF_TOPIC_P{number}")
        for panel in page["panels"]:
            words = layer_text(svg, f"dialogue-{panel['id']}")
            drift |= normalize(" ".join(words)) != normalize(panel["text"])
    if drift:
        issues.append("DIALOGUE")
    if overlay_drift:
        issues.append("OVERLAY")
    return issues


if __name__ == "__main__":
    data = load(ROOT, "03_referentiel_scientifique/exemples.json")
    steps, answer = replay(data["generation_fixture"])
    print(json.dumps({"question": data["question"], "cartes": data["tokenisation_gpt2"]["tokens"],
                      "modele": data["generation_fixture"], "trace": steps, "resultat": answer},
                     ensure_ascii=False, indent=2))
    problems = evaluate(ROOT)
    if problems:
        raise SystemExit(", ".join(problems))
