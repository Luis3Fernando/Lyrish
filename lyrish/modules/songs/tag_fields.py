"""Encuentra el texto de un campo en las etiquetas de un audio, sea ID3, Vorbis o MP4."""
from typing import Iterable

TITLE_KEYS = ("TIT2", "title", "©nam")
ARTIST_KEYS = ("TPE1", "artist", "©ART")
LYRICS_KEYS = ("USLT", "lyrics", "unsyncedlyrics", "©lyr")
FRAME_KEY_SEPARATOR = ":"

TagItem = tuple[str, object]


def find_text(tags: Iterable[TagItem], candidate_keys: tuple[str, ...]) -> str | None:
    wanted = {key.lower() for key in candidate_keys}
    for key, value in tags:
        if _base_key(key) not in wanted:
            continue
        text = _as_text(value)
        if text:
            return text
    return None


def _base_key(key: str) -> str:
    return key.split(FRAME_KEY_SEPARATOR, 1)[0].lower()


def _as_text(value: object) -> str:
    content = getattr(value, "text", value)
    if isinstance(content, (list, tuple)):
        content = content[0] if content else ""
    return str(content).strip()
