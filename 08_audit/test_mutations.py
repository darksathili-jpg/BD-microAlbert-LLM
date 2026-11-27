"""Vérifier que quatre dérives connues sont détectées sans toucher aux sources."""

import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

from trace_scientifique import evaluate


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
        self.edit_examples(lambda d: d["question_ids"].__setitem__(0, 999))
        self.assertIn("QUESTION_IDS", evaluate(self.root))

    def test_legacy_off_topic_diagram_is_detected(self):
        path = self.root / PILOT / "P11.svg"
        svg = path.read_text(encoding="utf-8")
        path.write_text(svg.replace("En → 12", "chat → 3"), encoding="utf-8")
        self.assertIn("QUESTION_CONTINUITY_P11", evaluate(self.root))
        self.assertIn("OFF_TOPIC_P11", evaluate(self.root))

    def test_missing_token_space_is_detected(self):
        def mutate(examples):
            tokens = examples["question_tokens"]
            index = next(i for i, token in enumerate(tokens) if token.startswith(" "))
            tokens[index] = tokens[index].removeprefix(" ")

        self.edit_examples(mutate)
        self.assertIn("TOKEN_RECONSTRUCTION", evaluate(self.root))

    def test_attention_to_future_position_is_detected(self):
        def mutate(examples):
            examples["causal_mask"][0][1] = 1

        self.edit_examples(mutate)
        self.assertIn("CAUSAL_MASK", evaluate(self.root))

    def test_wrong_selected_suffix_is_detected(self):
        def mutate(examples):
            last_step = examples["generation"][-1]
            last_step["selected"] = next(
                suffix for suffix in last_step["distribution"] if suffix != last_step["selected"]
            )

        self.edit_examples(mutate)
        self.assertIn("GENERATION", evaluate(self.root))

    def test_dialogue_drift_in_svg_is_detected(self):
        path = self.root / PILOT / "P09.svg"
        svg = path.read_text(encoding="utf-8")
        self.assertEqual(svg.count("Je découpe le texte"), 1)
        path.write_text(svg.replace("Je découpe le texte", "Je traduis le texte"), encoding="utf-8")
        self.assertIn("DIALOGUE", evaluate(self.root))


if __name__ == "__main__":
    unittest.main(verbosity=2)
