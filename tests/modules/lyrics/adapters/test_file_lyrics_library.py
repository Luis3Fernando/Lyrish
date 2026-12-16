"""Tests de la biblioteca de letras guardadas en una carpeta."""
from pathlib import Path

from lyrish.modules.lyrics.adapters.file_lyrics_library import FileLyricsLibrary
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song

SONG = Song(Path("x.mp3"), title="Canción", artist="Artista")
LYRICS = [LyricLine(1.5, "Hola"), LyricLine(3.0, "Mundo")]


def test_saved_lyrics_are_found_later(tmp_path: Path) -> None:
    library = FileLyricsLibrary(tmp_path / "lyrics")
    library.save(SONG, LYRICS)
    assert FileLyricsLibrary(tmp_path / "lyrics").find(SONG) == LYRICS


def test_saves_readable_lrc_file(tmp_path: Path) -> None:
    FileLyricsLibrary(tmp_path).save(SONG, LYRICS)
    assert (tmp_path / "Artista - Canción.lrc").read_text(encoding="utf-8") == "[00:01.50]Hola\n[00:03.00]Mundo\n"


def test_unknown_song_returns_none(tmp_path: Path) -> None:
    assert FileLyricsLibrary(tmp_path).find(SONG) is None


def test_failed_save_does_not_raise(tmp_path: Path) -> None:
    blocking_file = tmp_path / "ocupado"
    blocking_file.write_text("")
    FileLyricsLibrary(blocking_file).save(SONG, LYRICS)
    assert FileLyricsLibrary(blocking_file).find(SONG) is None
