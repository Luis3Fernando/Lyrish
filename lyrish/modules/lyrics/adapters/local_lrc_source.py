"""Fuente de letras: el archivo .lrc con el mismo nombre que la canción, en su misma carpeta."""
from lyrish.modules.lyrics.lrc_parser import decode_lrc, parse_lrc
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song

LRC_EXTENSION = ".lrc"


class LocalLrcSource:
    def find(self, song: Song) -> list[LyricLine] | None:
        lrc_path = song.path.with_suffix(LRC_EXTENSION)
        if not lrc_path.is_file():
            return None
        return parse_lrc(decode_lrc(lrc_path.read_bytes()))
