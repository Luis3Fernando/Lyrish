"""Tests de la reproducción de una canción con su letra."""
from io import StringIO
from pathlib import Path

from rich.console import Console

from lyrish.cli.song_player import SongPlayer
from lyrish.cli.languages.catalog import DEFAULT_LANGUAGE
from lyrish.cli.terminal import Terminal
from lyrish.cli.themes.catalog import DEFAULT_THEME
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.lyrics.service import LyricsService
from lyrish.modules.playback.interfaces import PlaybackError
from lyrish.modules.songs.models import Song
from tests.fakes import FakePlayer, FixedLoudnessReader, ScriptedKeyboard, skip_wait

SONG = Song(Path("cancion.mp3"))
LYRICS = [LyricLine(1.0, "Primera"), LyricLine(5.0, "Segunda"), LyricLine(9.0, "Tercera")]
TERMINAL_WIDTH = 80


class FixedLyricsSource:
    def find(self, song: Song) -> list[LyricLine] | None:
        return LYRICS


class BrokenPlayer(FakePlayer):
    def play(self, path: Path) -> None:
        raise PlaybackError("archivo dañado")


def _interactive_terminal(output: StringIO) -> Terminal:
    console = Console(file=output, width=TERMINAL_WIDTH, force_terminal=True, color_system=None)
    return Terminal(console, DEFAULT_THEME, DEFAULT_LANGUAGE, ScriptedKeyboard())


def _interrupt(seconds: float) -> None:
    raise KeyboardInterrupt


def test_shows_line_playing_and_reports_end(player: FakePlayer) -> None:
    output = StringIO()
    player.remaining_frames = 1
    player.elapsed = 6.0
    SongPlayer(player, LyricsService([FixedLyricsSource()]), FixedLoudnessReader(), skip_wait).play(_interactive_terminal(output), SONG)
    shown = output.getvalue()
    assert "Segunda" in shown
    assert "Terminó: cancion" in shown
    assert player.played == [SONG.path]
    assert player.stopped


def test_without_lyrics_says_so(player: FakePlayer) -> None:
    output = StringIO()
    player.remaining_frames = 1
    SongPlayer(player, LyricsService([]), FixedLoudnessReader(), skip_wait).play(_interactive_terminal(output), SONG)
    assert "Letra no disponible" in output.getvalue()


def test_ctrl_c_stops_song_and_returns(player: FakePlayer) -> None:
    output = StringIO()
    player.remaining_frames = 10
    SongPlayer(player, LyricsService([]), FixedLoudnessReader(), _interrupt).play(_interactive_terminal(output), SONG)
    assert "Detuviste cancion" in output.getvalue()
    assert player.stopped


def test_playback_error_is_reported() -> None:
    output = StringIO()
    SongPlayer(BrokenPlayer(), LyricsService([]), FixedLoudnessReader(), skip_wait).play(_interactive_terminal(output), SONG)
    assert "No pude reproducir cancion: archivo dañado" in output.getvalue()
