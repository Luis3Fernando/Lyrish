"""Biblioteca de letras: guarda en una carpeta las letras ya encontradas para usarlas sin internet."""
from pathlib import Path

from lyrish.modules.lyrics.adapters.lrc_file import read_lrc_file
from lyrish.modules.lyrics.lrc_parser import format_lrc
from lyrish.modules.lyrics.lyrics_file_name import lyrics_file_name
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song

LRC_FILE_ENCODING = "utf-8"


class FileLyricsLibrary:
    def __init__(self, folder: Path) -> None:
        self._folder = folder

    def find(self, song: Song) -> list[LyricLine] | None:
        return read_lrc_file(self._path_for(song))

    def save(self, song: Song, lines: list[LyricLine]) -> None:
        try:
            self._folder.mkdir(parents=True, exist_ok=True)
            self._path_for(song).write_text(format_lrc(lines), encoding=LRC_FILE_ENCODING)
        except OSError:
            return

    def _path_for(self, song: Song) -> Path:
        return self._folder / lyrics_file_name(song)
