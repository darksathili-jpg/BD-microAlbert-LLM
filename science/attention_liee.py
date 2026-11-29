"""Trace continue des deux premiers tokens NSI, à paramètres fictifs."""
import json
import math
from pathlib import Path


def softmax(scores):
    maximum = max(scores)
    exps = [math.exp(x - maximum) for x in scores]
    return [x / sum(exps) for x in exps]


def produit(vecteur, matrice):
    return [sum(a * b for a, b in zip(vecteur, col, strict=True))
            for col in zip(*matrice, strict=True)]


def trace(data):
    cfg = data["attention_liee"]
    tokens = data["tokenisation_gpt2"]["tokens"]
    source = tokens[:2]
    embeddings = [data["question_embeddings_2d"][t["texte"]] for t in source]
    x = [[a + b for a, b in zip(e, p, strict=True)]
         for e, p in zip(embeddings, cfg["positions"], strict=True)]
    q, k, v = [[produit(row, cfg[key]) for row in x]
               for key in ("WQ", "WK", "WV")]
    scores = [[sum(a * b for a, b in zip(query, key, strict=True)) / math.sqrt(len(query))
               if j <= i else None for j, key in enumerate(k)]
              for i, query in enumerate(q)]
    poids = [softmax([z for z in row if z is not None]) + [0.0] * (len(x) - i - 1)
             for i, row in enumerate(scores)]
    contexte = [[sum(w * val[c] for w, val in zip(row, v, strict=True))
                 for c in range(len(v[0]))] for row in poids]
    residu = [[a + b for a, b in zip(row, ctx, strict=True)]
              for row, ctx in zip(x, contexte, strict=True)]
    candidats = [tokens[i] for i in cfg["candidats"]]
    logits = produit(residu[-1], cfg["Wsortie"])
    return {"tokens": source, "embeddings": embeddings, "positions": cfg["positions"],
            "x": x, "q": q, "k": k, "v": v, "scores": scores, "poids": poids,
            "contexte": contexte, "residu": residu, "candidats": candidats,
            "logits": logits, "probabilites": softmax(logits)}


if __name__ == "__main__":
    data = json.loads((Path(__file__).resolve().parents[1] /
                       "03_referentiel_scientifique/exemples.json").read_text(encoding="utf-8"))
    print(json.dumps(trace(data), ensure_ascii=False, indent=2))
