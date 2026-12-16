"""Ubica la línea de la letra que corresponde a un momento de la canción."""
from bisect import bisect_right
from typing import Sequence

from lyrish.modules.lyrics.models import LyricLine, LyricPosition


def locate_line(lines: Sequence[LyricLine], elapsed_seconds: float) -> LyricPosition:
    upcoming_index = bisect_right(lines, elapsed_seconds, key=_start_seconds)
    current_index = upcoming_index - 1
    return LyricPosition(
        previous=_line_at(lines, current_index - 1),
        current=_line_at(lines, current_index),
        upcoming=_line_at(lines, upcoming_index),
    )


def _start_seconds(line: LyricLine) -> float:
    return line.start_seconds


def _line_at(lines: Sequence[LyricLine], index: int) -> LyricLine | None:
    return lines[index] if 0 <= index < len(lines) else None
