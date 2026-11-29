"""Entraîner un poids de sortie du jouet causal, sans prétendre entraîner GPT-2."""
import copy
import json
import math
from pathlib import Path
from science.attention_liee import trace


def etat(data, w):
    local = copy.deepcopy(data)
    local["attention_liee"]["Wsortie"][0][0] = w
    t = trace(local)
    cible = data["tokenisation_gpt2"]["tokens"][data["entrainement_lie"]["cible_position"]]
    assert cible["position"] == len(t["tokens"])
    assert cible["id"] == t["candidats"][0]["id"]
    p = t["probabilites"][0]
    h = t["residu"][-1][0]
    # Dérivée de -ln(softmax(logits)[0]) par rapport à Wsortie[0][0].
    return {"w": w, "logits": t["logits"], "probabilites": t["probabilites"],
            "loss": -math.log(p), "gradient": h * (p - 1)}


def apprentissage(data):
    cfg = data["entrainement_lie"]
    w = cfg["w_initial"]
    states = []
    for i in range(cfg["iterations"] + 1):
        state = etat(data, w)
        states.append({"iteration": i, **state})
        w -= cfg["eta"] * state["gradient"]
    t = trace(data)
    return {"prefix": "".join(x["texte"] for x in t["tokens"]),
            "candidats": t["candidats"], "cible": t["candidats"][0],
            "representation": t["residu"][-1], "eta": cfg["eta"],
            "states": states}


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "03_referentiel_scientifique/exemples.json").read_text(encoding="utf-8"))
    print(json.dumps(apprentissage(data), ensure_ascii=False, indent=2))
