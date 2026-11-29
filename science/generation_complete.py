"""Génération pédagogique conditionnelle par fréquences de préfixes, pas un LLM."""
from collections import Counter
import json
from pathlib import Path

FIN = "[FIN]"


def replay(fixture):
    """Sélection gloutonne à partir d'une réponse vide ; tokenisation GPT-2 réelle."""
    import tiktoken
    if fixture["prefix"] != "" or not fixture["question"] or not fixture["corpus"]:
        raise ValueError("Question, corpus et réponse initiale vide requis.")
    enc = tiktoken.get_encoding("gpt2")
    eos = enc.eot_token
    corpus = [enc.encode_ordinary(text) + [eos] for text in fixture["corpus"]]
    ids, steps = [], []
    def label(token):
        return FIN if token == eos else enc.decode_single_token_bytes(token).decode("utf-8")
    for _ in range(128):
        counts = Counter(row[len(ids)] for row in corpus
                         if len(row) > len(ids) and row[:len(ids)] == ids)
        if not counts:
            raise ValueError("Aucune continuation observée.")
        selected = min(counts, key=lambda token: (-counts[token], token))
        total = sum(counts.values())
        steps.append({
            "prefix": enc.decode(ids),
            "distribution": {label(token): n / total for token, n in counts.items()},
            "counts": {label(token): n for token, n in counts.items()},
            "selected": label(selected),
            "selected_id": selected,
        })
        if selected == eos:
            return steps, enc.decode(ids)
        ids.append(selected)
    raise ValueError("Limite de sécurité atteinte sans token de fin.")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "03_referentiel_scientifique/exemples.json").read_text(encoding="utf-8"))
    steps, answer = replay(data["generation_fixture"])
    print(json.dumps({"question": data["question"], "steps": steps, "answer": answer},
                     ensure_ascii=False, indent=2))
