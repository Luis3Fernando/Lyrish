"""Lee un archivo .lrc del disco y devuelve sus líneas, o nada si no existe."""
from pathlib import Path

from lyrish.modules.lyrics.lrc_parser import decode_lrc, parse_lrc
from lyrish.modules.lyrics.models import LyricLine


def read_lrc_file(path: Path) -> list[LyricLine] | None:
    if not path.is_file():
        return None
    return parse_lrc(decode_lrc(path.read_bytes()))
