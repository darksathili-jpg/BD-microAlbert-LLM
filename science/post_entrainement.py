"""Préparation d'un exemple SFT et optimisation pédagogique d'un score."""
import json
import math
from pathlib import Path


def experience(data):
    import tiktoken
    cfg = data["post_entrainement"]
    enc = tiktoken.get_encoding("gpt2")
    prompt = enc.encode_ordinary(cfg["instruction"]) + enc.encode_ordinary(cfg["separateur"])
    answer = enc.encode_ordinary(cfg["reponse"])
    ids = prompt + answer + [enc.eot_token]
    # Les entrées et les cibles sont décalées d'une position.
    targets = ids[1:]
    mask = [int(i >= len(prompt)) for i in range(1, len(ids))]
    # Sous-problème : deux candidats seulement au premier token de réponse.
    # Le score du premier token cible est w ; celui de l'alternative est fixé à 0.
    target = answer[0]
    alternative = enc.encode_ordinary("Python")[0]
    assert target != alternative
    w = cfg["w_initial"]
    states = []
    for i in range(cfg["iterations"] + 1):
        p = 1 / (1 + math.exp(-w))
        loss = -math.log(p)
        grad = p - 1
        states.append({"iteration": i, "w": w, "p": p, "loss": loss, "gradient": grad})
        w -= cfg["eta"] * grad
    return {"prompt_ids": prompt, "answer_ids": answer, "ids": ids,
            "inputs": ids[:-1], "targets": targets, "mask": mask,
            "first_target_id": target, "alternative_id": alternative,
            "first_target": enc.decode([target]), "alternative_token": enc.decode([alternative]),
            "states": states,
            "preference": {"chosen": cfg["reponse"], "rejected": cfg["alternative"]}}


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "03_referentiel_scientifique/exemples.json").read_text(encoding="utf-8"))
    print(json.dumps(experience(data), ensure_ascii=False, indent=2))
