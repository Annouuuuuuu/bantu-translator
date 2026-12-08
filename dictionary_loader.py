import json
from pathlib import Path

class DictionaryLoader:
    def __init__(self, path: str):
        self.path = Path(path)
        self.dictionary = self._load()

    def _load(self) -> dict:
        if not self.path.exists():
            raise FileNotFoundError(f"Dictionnaire introuvable : {self.path}")
        with open(self.path, "r", encoding="utf-8") as f:
            data = json.load(f)
        # normalisation : clés en minuscules
        return {k.lower(): v for k, v in data.items()}

    def translate_word(self, word: str) -> str:
        """Traduit un mot seul (fallback = mot original)."""
        return self.dictionary.get(word.lower(), word)