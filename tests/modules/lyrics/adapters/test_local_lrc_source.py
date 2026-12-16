"""Tests de la fuente de letras que lee el .lrc junto a la canción."""
from pathlib import Path

from lyrish.modules.lyrics.adapters.local_lrc_source import LocalLrcSource
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song


def test_reads_lrc_next_to_song(tmp_path: Path) -> None:
    (tmp_path / "cancion.lrc").write_text("[00:01.00]Hola\n", encoding="utf-8")
    assert LocalLrcSource().find(Song(tmp_path / "cancion.mp3")) == [LyricLine(1.0, "Hola")]


def test_without_lrc_returns_none(tmp_path: Path) -> None:
    assert LocalLrcSource().find(Song(tmp_path / "cancion.mp3")) is None


def test_reads_lrc_saved_in_windows_encoding(tmp_path: Path) -> None:
    (tmp_path / "cancion.lrc").write_bytes("[00:02.00]Canción\n".encode("cp1252"))
    assert LocalLrcSource().find(Song(tmp_path / "cancion.flac")) == [LyricLine(2.0, "Canción")]
