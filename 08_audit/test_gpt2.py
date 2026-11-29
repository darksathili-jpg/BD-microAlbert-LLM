"""Rejouer indépendamment le pilote avec le vrai encodage GPT-2."""

import json
from pathlib import Path
import unittest

import tiktoken

from trace_scientifique import GPT2_IDS, QUESTION


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "03_referentiel_scientifique/exemples.json"



class GPT2Tokenisation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads(EXAMPLES.read_text(encoding="utf-8"))["tokenisation_gpt2"]
        cls.encoding = tiktoken.get_encoding("gpt2")

    def test_exact_ids_and_metadata(self):
        fixture = self.fixture
        self.assertEqual(fixture["bibliotheque"], "tiktoken")
        self.assertEqual(fixture["version"], tiktoken.__version__)
        self.assertEqual(fixture["tokeniseur"], self.encoding.name)
        self.assertEqual(fixture["texte_original"], QUESTION)
        generated = self.encoding.encode_ordinary(QUESTION)
        self.assertEqual(generated, GPT2_IDS)
        self.assertEqual([part["id"] for part in fixture["tokens"]], generated)
        self.assertEqual(fixture["nombre_tokens"], len(generated))

    def test_exact_bytes_and_display_text(self):
        for position, part in enumerate(self.fixture["tokens"]):
            with self.subTest(position=position):
                self.assertEqual(part["position"], position)
                original_bytes = self.encoding.decode_single_token_bytes(part["id"])
                self.assertEqual(bytes(part["octets"]), original_bytes)
                self.assertEqual(part["texte"], original_bytes.decode("utf-8", errors="strict"))
        rebuilt = b"".join(bytes(part["octets"]) for part in self.fixture["tokens"])
        self.assertEqual(rebuilt, QUESTION.encode("utf-8"))
        self.assertEqual(self.encoding.decode(GPT2_IDS), QUESTION)
        self.assertEqual(self.fixture["texte_decode"], QUESTION)


    def test_corpus_continuations_are_single_gpt2_tokens(self):
        examples = json.loads(EXAMPLES.read_text(encoding="utf-8"))
        prefix = examples["corpus_pedagogique"]["prefix"]
        for token in set(examples["toy_corpus_continuations"]):
            ids = self.encoding.encode_ordinary(token)
            self.assertEqual(len(ids), 1, token)
            self.assertEqual(self.encoding.encode_ordinary(prefix + token),
                             self.encoding.encode_ordinary(prefix) + ids)
            self.assertEqual(self.encoding.decode(ids), token)

    def test_gpt2_merge_trace(self):
        trace = self.fixture["trace_fusions"]
        self.assertEqual(trace["fragment"], " utilise")
        parts = [bytes([octet]) for octet in trace["fragment"].encode("utf-8")]
        ranks = self.encoding._mergeable_ranks
        for step in trace["etapes"]:
            pairs = [left + right for left, right in zip(parts, parts[1:])]
            rank, index = min(
                (ranks[pair], index) for index, pair in enumerate(pairs) if pair in ranks
            )
            left, right = parts[index:index + 2]
            fusion = left + right
            self.assertEqual(left, step["gauche"].encode("utf-8"))
            self.assertEqual(right, step["droite"].encode("utf-8"))
            self.assertEqual(fusion, step["fusion"].encode("utf-8"))
            self.assertEqual(rank, step["rang"])
            parts[index:index + 2] = [fusion]
            self.assertEqual(parts, [part.encode("utf-8") for part in step["etat"]])
        self.assertFalse(any(left + right in ranks for left, right in zip(parts, parts[1:])))
        ids = self.encoding.encode_ordinary(trace["fragment"])
        self.assertEqual(ids, trace["ids"])
        self.assertEqual([self.encoding.decode_single_token_bytes(token_id) for token_id in ids], parts)


if __name__ == "__main__":
    unittest.main(verbosity=2)
