import json
from pathlib import Path
from translator import Translator

class FileHandler:
    def __init__(self, translator: Translator):
        self.translator = translator

    def translate_txt(self, input_path: str, output_path: str) -> None:
        with open(input_path, "r", encoding="utf-8") as f:
            content = f.read()

        translated = self.translator.translate_text(content)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(translated)

    def translate_json(self, input_path: str, output_path: str) -> None:
        with open(input_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        translated_data = self._translate_json_recursive(data)

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(translated_data, f, ensure_ascii=False, indent=2)

    def _translate_json_recursive(self, obj):
        """Traduit récursivement toutes les chaînes du JSON."""
        if isinstance(obj, str):
            return self.translator.translate_text(obj)
        elif isinstance(obj, dict):
            return {k: self._translate_json_recursive(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._translate_json_recursive(item) for item in obj]
        return obj  # nombres, booléens, null : inchangés