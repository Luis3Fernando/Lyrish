"""Convierte una ruta pegada por el usuario, con o sin comillas, en un Path."""
from pathlib import Path

QUOTE_CHARACTERS = "\"'"


def parse_user_path(raw_path: str) -> Path:
    return Path(raw_path.strip().strip(QUOTE_CHARACTERS)).expanduser()
