"""Tests del recorrido de carpetas buscando canciones."""
from pathlib import Path

from lyrish.modules.library.adapters.filesystem_song_scanner import FileSystemSongScanner

SONG_SUFFIX = ".mp3"


def _is_song(path: Path) -> bool:
    return path.suffix == SONG_SUFFIX


def test_finds_songs_in_subfolders_sorted(tmp_path: Path) -> None:
    (tmp_path / "rock" / "disco").mkdir(parents=True)
    for name in ("b.mp3", "rock/disco/a.mp3", "portada.jpg"):
        (tmp_path / name).write_bytes(b"")
    assert FileSystemSongScanner(_is_song).find_songs(tmp_path) == (
        tmp_path / "b.mp3",
        tmp_path / "rock" / "disco" / "a.mp3",
    )


def test_missing_folder_has_no_songs(tmp_path: Path) -> None:
    assert FileSystemSongScanner(_is_song).find_songs(tmp_path / "no-existe") == ()
