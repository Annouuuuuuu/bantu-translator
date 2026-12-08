import argparse
from pathlib import Path

from dictionary_loader import DictionaryLoader
from translator import Translator
from file_handler import FileHandler

def build_translator(dict_path: str) -> Translator:
    loader = DictionaryLoader(dict_path)
    return Translator(loader)

def main():
    parser = argparse.ArgumentParser(description="Traducteur JSON")
    parser.add_argument("input", help="Fichier à traduire (.txt ou .json)")
    parser.add_argument("output", help="Fichier de sortie")
    parser.add_argument("--dict", required=True, help="Dictionnaire JSON")
    args = parser.parse_args()

    translator = build_translator(args.dict)
    handler = FileHandler(translator)

    ext = Path(args.input).suffix.lower()
    if ext == ".txt":
        handler.translate_txt(args.input, args.output)
    elif ext == ".json":
        handler.translate_json(args.input, args.output)
    else:
        raise ValueError(f"Extension non supportée : {ext}")

    print(f"✅ Traduction terminée → {args.output}")

if __name__ == "__main__":
    main()