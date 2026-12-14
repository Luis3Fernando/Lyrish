"""Lectura del formato LRC: líneas como `[mm:ss.xx] texto`."""
import re

from lyrish.lyrics.models import LyricLine

_LINE = re.compile(r"\[(\d{2}):([\d.]+)\](.*)")


def parse_lrc(content):
    """Convierte el texto de un .lrc en una lista de LyricLine ordenada por tiempo."""
    lines = []
    for raw in content.splitlines():
        match = _LINE.match(raw.strip())
        if match:
            minutes, seconds, text = match.groups()
            lines.append(LyricLine(int(minutes) * 60 + float(seconds), text.strip()))
    return sorted(lines, key=lambda line: line.time)


def load_lrc(path):
    """Lee un archivo .lrc del disco. Lanza FileNotFoundError si no existe."""
    with open(path, encoding="utf-8") as file:
        return parse_lrc(file.read())
