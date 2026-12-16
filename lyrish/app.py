"""Punto de composición: crea las piezas de la app y las conecta."""
import time

from rich.console import Console

from lyrish.cli.commands.catalog import COMMANDS
from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.session import Session
from lyrish.cli.shell import run_shell
from lyrish.cli.song_player import SongPlayer
from lyrish.cli.terminal import Terminal
from lyrish.cli.themes.catalog import DEFAULT_THEME
from lyrish.modules.lyrics.adapters.embedded_lyrics_source import EmbeddedLyricsSource
from lyrish.modules.lyrics.adapters.local_lrc_source import LocalLrcSource
from lyrish.modules.lyrics.service import LyricsService
from lyrish.modules.playback.adapters.pygame_player import PygamePlayer
from lyrish.modules.playback.playback_clock import PlaybackClock
from lyrish.modules.songs.adapters.mutagen_song_reader import MutagenSongReader


def main() -> None:
    song_player = SongPlayer(
        player=PygamePlayer(PlaybackClock(time.monotonic)),
        lyrics=LyricsService([LocalLrcSource(), EmbeddedLyricsSource()]),
        wait=time.sleep,
    )
    session = Session(
        terminal=Terminal(Console(), DEFAULT_THEME),
        commands=CommandRegistry(COMMANDS),
        song_reader=MutagenSongReader(),
        song_player=song_player,
    )
    run_shell(session)
