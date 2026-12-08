import json
import tempfile
import unittest
from pathlib import Path

from dictionary_loader import DictionaryLoader
from translator import Translator


class TranslatorPhraseTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        dictionary_path = Path(self.temp_dir.name) / "dictionary.json"
        dictionary_path.write_text(
            json.dumps(
                {
                    "sign": "sign-word",
                    "up": "up-word",
                    "sign up": "jane",
                    "good": "bwam",
                    "evening": "evening-word",
                    "good evening": "bwam bwa ndolo",
                }
            ),
            encoding="utf-8",
        )
        self.translator = Translator(DictionaryLoader(str(dictionary_path)))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_translates_phrase_before_individual_words(self):
        self.assertEqual(self.translator.translate_text("sign up"), "jane")

    def test_phrase_matching_ignores_case_and_repeated_whitespace(self):
        self.assertEqual(self.translator.translate_text("SIGN  UP"), "Jane")

    def test_phrase_matching_preserves_surrounding_punctuation(self):
        self.assertEqual(
            self.translator.translate_text("Please, sign up!"),
            "Please, jane!",
        )

    def test_longest_phrase_is_matched_first(self):
        self.assertEqual(
            self.translator.translate_text("good evening"),
            "bwam bwa ndolo",
        )

    def test_hyphen_does_not_count_as_phrase_whitespace(self):
        self.assertEqual(
            self.translator.translate_text("sign-up"),
            "sign-word-up-word",
        )


if __name__ == "__main__":
    unittest.main()
