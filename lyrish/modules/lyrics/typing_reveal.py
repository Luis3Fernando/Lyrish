"""Calcula cuántas letras de la línea actual se ven mientras se escribe sola."""
from math import floor

from lyrish.modules.lyrics.models import LyricPosition

SHARE_OF_LINE_SPENT_TYPING = 0.6
SLOWEST_CHARACTERS_PER_SECOND = 15.0
FULLY_TYPED = 1.0


def visible_characters(position: LyricPosition, elapsed_seconds: float) -> int:
    line = position.current
    if line is None:
        return 0
    typing_seconds = _typing_seconds(position)
    if typing_seconds <= 0:
        return len(line.text)
    progress = min((elapsed_seconds - line.start_seconds) / typing_seconds, FULLY_TYPED)
    return max(floor(len(line.text) * progress), 0)


def _typing_seconds(position: LyricPosition) -> float:
    slowest_typing_seconds = len(position.current.text) / SLOWEST_CHARACTERS_PER_SECOND
    if position.upcoming is None:
        return slowest_typing_seconds
    line_seconds = position.upcoming.start_seconds - position.current.start_seconds
    return min(line_seconds * SHARE_OF_LINE_SPENT_TYPING, slowest_typing_seconds)
