"""Vérifier que les dérives connues sont détectées sans toucher aux sources."""

import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET

from trace_scientifique import SVG, evaluate


ROOT = Path(__file__).resolve().parents[1]
DATA = Path("03_referentiel_scientifique/exemples.json")
STORYBOARD = Path("05_storyboard/planches.json")
PILOT = Path("10_livraison/pilote")


class TraceMutations(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory(prefix="microalbert-mutations-")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        fixtures = [DATA, STORYBOARD, *(PILOT / f"P{page:02d}.svg" for page in range(9, 13))]
        for relative in fixtures:
            destination = self.root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, destination)

    def edit_examples(self, mutate):
        path = self.root / DATA
        examples = json.loads(path.read_text(encoding="utf-8"))
        mutate(examples)
        path.write_text(json.dumps(examples, ensure_ascii=False), encoding="utf-8")

    def test_reference_sources_are_accepted(self):
        self.assertEqual(evaluate(self.root), [])

    def test_wrong_question_id_is_detected(self):
        self.edit_examples(lambda d: d["tokenisation_gpt2"]["tokens"][0].__setitem__("id", 999))
        self.assertIn("QUESTION_IDS", evaluate(self.root))

    def test_legacy_off_topic_diagram_is_detected(self):
        path = self.root / PILOT / "P11.svg"
        svg = ET.parse(path)
        diagram = svg.find(f".//{SVG}g[@id='diagramme-P11C3']")
        card = next(element for element in diagram.iter(SVG + "text") if element.text == "En")
        card.text = "chat"
        svg.write(path, encoding="utf-8")
        self.assertIn("QUESTION_CONTINUITY_P11", evaluate(self.root))
        self.assertIn("OFF_TOPIC_P11", evaluate(self.root))

    def test_repeated_hyphen_id_drift_in_art_is_detected(self):
        path = self.root / PILOT / "P11.svg"
        svg = ET.parse(path)
        cards = svg.find(f".//{SVG}g[@id='inscriptions-P11C3']")
        labels = list(cards.iter(SVG + "text"))
        self.assertEqual([label.text for label in labels], ["-", "12", "-", "12"])
        labels[-1].text = "16"
        svg.write(path, encoding="utf-8")
        self.assertIn("QUESTION_CONTINUITY_P11", evaluate(self.root))

    def test_missing_token_space_is_detected(self):
        def mutate(examples):
            tokens = examples["tokenisation_gpt2"]["tokens"]
            token = next(token for token in tokens if token["texte"].startswith(" "))
            token["texte"] = token["texte"].removeprefix(" ")

        self.edit_examples(mutate)
        self.assertIn("TOKEN_RECONSTRUCTION", evaluate(self.root))

    def test_wrong_bpe_rank_is_detected(self):
        def change_rank(data):
            last = data["tokenisation_gpt2"]["trace_fusions"]["etapes"][-1]
            last["rang"] += 1

        self.edit_examples(change_rank)
        self.assertIn("BPE_TRACE", evaluate(self.root))

    def test_attention_to_future_position_is_detected(self):
        def mutate(examples):
            examples["causal_mask"][0][1] = 1

        self.edit_examples(mutate)
        self.assertIn("CAUSAL_MASK", evaluate(self.root))

    def test_wrong_generation_corpus_is_detected(self):
        def mutate(examples):
            fixture = examples["generation_fixture"]
            fixture["corpus"] = [text.replace("Python", "Java") for text in fixture["corpus"]]
        self.edit_examples(mutate)
        self.assertIn("GENERATION", evaluate(self.root))

    def test_prefabricated_answer_prefix_is_detected(self):
        self.edit_examples(lambda d: d["generation_fixture"].__setitem__("prefix", "En NSI"))
        self.assertIn("GENERATION", evaluate(self.root))

    def test_dialogue_drift_in_svg_is_detected(self):
        path = self.root / PILOT / "P09.svg"
        svg = ET.parse(path)
        dialogue = svg.find(f".//{SVG}g[@id='dialogue-P09C1']")
        line = next(dialogue.iter(SVG + "text"))
        self.assertTrue(line.text)
        line.text = "Je traduis ton texte."
        svg.write(path, encoding="utf-8")
        self.assertIn("DIALOGUE", evaluate(self.root))


if __name__ == "__main__":
    unittest.main(verbosity=2)
