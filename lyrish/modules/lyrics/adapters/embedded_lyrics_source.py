"""Fuente de letras: la letra en formato LRC guardada en las etiquetas del audio."""
from lyrish.modules.lyrics.lrc_parser import parse_lrc
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song


class EmbeddedLyricsSource:
    def find(self, song: Song) -> list[LyricLine] | None:
        if not song.embedded_lyrics:
            return None
        return parse_lrc(song.embedded_lyrics)
