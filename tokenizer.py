import re

# Mot = lettres (y compris accentuées) et apostrophes internes
TOKEN_REGEX = re.compile(r"[A-Za-zÀ-ÿ0-9']+|[^A-Za-zÀ-ÿ0-9'\s]+|\s+")

def tokenize(text: str) -> list[str]:
    """Découpe en mots, ponctuation et espaces (tout est conservé)."""
    return TOKEN_REGEX.findall(text)

def is_word(token: str) -> bool:
    return bool(re.match(r"[A-Za-zÀ-ÿ0-9']", token))