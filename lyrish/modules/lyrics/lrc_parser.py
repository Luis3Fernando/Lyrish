"""Lectura y escritura del formato LRC: líneas como `[mm:ss.xx] texto`."""
import re
from typing import Iterable

from lyrish.modules.lyrics.models import LyricLine

LRC_EXTENSION = ".lrc"
SECONDS_PER_MINUTE = 60
MILLISECONDS_PER_SECOND = 1000
CENTISECONDS_PER_SECOND = 100
PREFERRED_ENCODINGS = ("utf-8-sig", "cp1252")
LAST_RESORT_ENCODING = "latin-1"

MINUTES_TEXT = r"\d+"
SECONDS_TEXT = r"\d{1,2}(?:[.:]\d{1,3})?"
TIMESTAMP_PATTERN = re.compile(rf"\[({MINUTES_TEXT}):({SECONDS_TEXT})\]")
TIMED_LINE_PATTERN = re.compile(rf"^((?:\[{MINUTES_TEXT}:{SECONDS_TEXT}\])+)(.*)$")
OFFSET_PATTERN = re.compile(r"^\[offset:\s*([+-]?\d+)\s*\]$", re.IGNORECASE)


def parse_lrc(content: str) -> list[LyricLine]:
    raw_lines = [raw.strip() for raw in content.splitlines()]
    offset_seconds = _find_offset_seconds(raw_lines)
    lines = [line for raw in raw_lines for line in _parse_timed_line(raw, offset_seconds)]
    return sorted(lines, key=lambda line: line.start_seconds)


def format_lrc(lines: Iterable[LyricLine]) -> str:
    return "".join(f"{_format_timestamp(line.start_seconds)}{line.text}\n" for line in lines)


def decode_lrc(raw: bytes) -> str:
    for encoding in PREFERRED_ENCODINGS:
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw.decode(LAST_RESORT_ENCODING)


def _find_offset_seconds(raw_lines: list[str]) -> float:
    for raw in raw_lines:
        match = OFFSET_PATTERN.match(raw)
        if match:
            return int(match.group(1)) / MILLISECONDS_PER_SECOND
    return 0.0


def _parse_timed_line(raw: str, offset_seconds: float) -> list[LyricLine]:
    match = TIMED_LINE_PATTERN.match(raw)
    if match is None:
        return []
    timestamps, text = match.groups()
    return [
        LyricLine(max(0.0, _to_seconds(minutes, seconds) - offset_seconds), text.strip())
        for minutes, seconds in TIMESTAMP_PATTERN.findall(timestamps)
    ]


def _to_seconds(minutes: str, seconds: str) -> float:
    return int(minutes) * SECONDS_PER_MINUTE + float(seconds.replace(":", "."))


def _format_timestamp(seconds: float) -> str:
    centiseconds = round(seconds * CENTISECONDS_PER_SECOND)
    minutes, remaining = divmod(centiseconds, SECONDS_PER_MINUTE * CENTISECONDS_PER_SECOND)
    whole_seconds, fraction = divmod(remaining, CENTISECONDS_PER_SECOND)
    return f"[{minutes:02d}:{whole_seconds:02d}.{fraction:02d}]"
