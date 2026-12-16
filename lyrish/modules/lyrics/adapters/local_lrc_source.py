"""Fuente de letras: el archivo .lrc con el mismo nombre que la canción, en su misma carpeta."""
from lyrish.modules.lyrics.adapters.lrc_file import read_lrc_file
from lyrish.modules.lyrics.lrc_parser import LRC_EXTENSION
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song


class LocalLrcSource:
    def find(self, song: Song) -> list[LyricLine] | None:
        return read_lrc_file(song.path.with_suffix(LRC_EXTENSION))
