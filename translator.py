import re

from dictionary_loader import DictionaryLoader
from tokenizer import tokenize, is_word


class Translator:
    def __init__(self, dictionary: DictionaryLoader):
        self.dictionary = dictionary
        phrases = [
            (" ".join(key.split()), value)
            for key, value in dictionary.dictionary.items()
            if " " in key.strip()
        ]
        phrases.sort(key=lambda item: (len(item[0].split()), len(item[0])), reverse=True)

        self.phrase_translations = {
            phrase.casefold(): translated for phrase, translated in phrases
        }
        if phrases:
            alternatives = (
                r"\s+".join(re.escape(part) for part in phrase.split())
                for phrase, _ in phrases
            )
            self.phrase_pattern = re.compile(
                r"(?<!\w)(?:" + "|".join(alternatives) + r")(?!\w)",
                re.IGNORECASE,
            )
        else:
            self.phrase_pattern = None

    def translate_text(self, text: str) -> str:
        if self.phrase_pattern is None:
            return self._translate_words(text)

        result = []
        cursor = 0
        for match in self.phrase_pattern.finditer(text):
            result.append(self._translate_words(text[cursor:match.start()]))
            phrase = " ".join(match.group().casefold().split())
            translated = self.phrase_translations[phrase]
            if match.group()[0].isupper() and translated:
                translated = translated[0].upper() + translated[1:]
            result.append(translated)
            cursor = match.end()

        result.append(self._translate_words(text[cursor:]))
        return "".join(result)

    def _translate_words(self, text: str) -> str:
        tokens = tokenize(text)
        result = []

        for token in tokens:
            if is_word(token):
                translated = self.dictionary.translate_word(token)

                # préserver la casse initiale
                if token[0].isupper() and translated:
                    translated = translated[0].upper() + translated[1:]

                result.append(translated)
            else:
                # ponctuation, espaces, symboles : inchangés
                result.append(token)

        return "".join(result)