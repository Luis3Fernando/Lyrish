"""Búsqueda de canciones por palabras, sin importar mayúsculas ni tildes."""
import unicodedata
from pathlib import Path

SEARCHABLE_PATH_PARTS = 3


def matches_query(path: Path, query: str) -> bool:
    searchable = _normalize(" ".join(path.parts[-SEARCHABLE_PATH_PARTS:]))
    return all(word in searchable for word in _normalize(query).split())


def _normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text.casefold())
    return "".join(character for character in decomposed if not unicodedata.combining(character))
