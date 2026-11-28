"""Mesurer la tokenisation GPT-2 et rejouer un exemple de fusion."""
import argparse
from collections import Counter
from importlib.metadata import version
import json
from pathlib import Path

import tiktoken


SOURCE = Path(__file__).resolve().parents[1] / "03_referentiel_scientifique/exemples.json"
FRAGMENT = " utilise"


def trace_fusions(encoding, fragment):
    # Le tableau interne de tiktoken est lu uniquement pour expliquer l’ordre des fusions.
    # La sortie de référence reste celle de encode_ordinary.
    ranks = encoding._mergeable_ranks
    pieces = [bytes([octet]) for octet in fragment.encode("utf-8")]
    steps = []
    while True:
        candidates = [
            (ranks[left + right], index)
            for index, (left, right) in enumerate(zip(pieces, pieces[1:]))
            if left + right in ranks
        ]
        if not candidates:
            break
        rank, index = min(candidates)
        left, right = pieces[index:index + 2]
        pieces[index:index + 2] = [left + right]
        steps.append({
            "gauche": left.decode("ascii"), "droite": right.decode("ascii"),
            "fusion": (left + right).decode("ascii"), "rang": rank,
            "etat": [part.decode("ascii") for part in pieces],
        })
    ids = encoding.encode_ordinary(fragment)
    assert [encoding.decode_single_token_bytes(token_id) for token_id in ids] == pieces
    return {"fragment": fragment, "etapes": steps, "ids": ids}


def mesure(texte):
    encoding = tiktoken.get_encoding("gpt2")
    ids = encoding.encode_ordinary(texte)
    tokens = []
    for position, token_id in enumerate(ids):
        raw = encoding.decode_single_token_bytes(token_id)
        try:
            extrait = raw.decode("utf-8")
        except UnicodeDecodeError:
            # Un token peut contenir seulement une partie d’un caractère UTF-8.
            extrait = None
        tokens.append({"position": position, "id": token_id, "texte": extrait, "octets": list(raw)})
    return {
        "bibliotheque": "tiktoken", "version": version("tiktoken"), "tokeniseur": encoding.name,
        "texte_original": texte, "tokens": tokens, "nombre_tokens": len(tokens),
        "texte_decode": encoding.decode(ids, errors="strict"), "trace_fusions": trace_fusions(encoding, FRAGMENT),
    }


def apprentissage_jouet():
    corpus = [["a", "b"], ["a", "b"], ["a", "c"]]
    counts = Counter(pair for word in corpus for pair in zip(word, word[1:]))
    best = max(counts, key=counts.get)
    return {
        "provenance": "Corpus fictif ; illustration de l’apprentissage, sans lien avec le corpus de GPT-2.",
        "corpus": corpus,
        "paires": [{"unites": list(pair), "effectif": count} for pair, count in counts.items()],
        "fusion": {"unites": list(best), "resultat": "".join(best)},
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--ecrire", action="store_true", help="Actualiser les données de production.")
    args = cli.parse_args()
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    actual = mesure(data["question"])
    toy = apprentissage_jouet()
    if args.ecrire:
        for old in ("question_tokens", "question_vocab", "question_ids", "tokenizer_note"):
            data.pop(old, None)
        data.update(tokenisation_gpt2=actual, apprentissage_bpe_jouet=toy)
        SOURCE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    elif actual != data["tokenisation_gpt2"] or toy != data["apprentissage_bpe_jouet"]:
        raise SystemExit("Les données BPE ne correspondent pas au calcul.")
    print(f'{actual["tokeniseur"]} · {actual["bibliotheque"]} {actual["version"]} · {actual["nombre_tokens"]} tokens')


if __name__ == "__main__":
    main()
