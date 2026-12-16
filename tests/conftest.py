"""Piezas compartidas por los tests: una sesión con la salida capturada y un reproductor falso."""
from io import StringIO

import pytest
from rich.console import Console

from lyrish.cli.commands.catalog import COMMANDS
from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.session import Session
from lyrish.cli.song_player import SongPlayer
from lyrish.cli.terminal import Terminal
from lyrish.cli.themes.catalog import DEFAULT_THEME
from lyrish.modules.lyrics.service import LyricsService
from tests.fakes import FakePlayer, PathOnlySongReader, skip_wait

TEST_CONSOLE_WIDTH = 120


@pytest.fixture
def output() -> StringIO:
    return StringIO()


@pytest.fixture
def player() -> FakePlayer:
    return FakePlayer()


@pytest.fixture
def session(output: StringIO, player: FakePlayer) -> Session:
    console = Console(file=output, width=TEST_CONSOLE_WIDTH, color_system=None)
    return Session(
        terminal=Terminal(console, DEFAULT_THEME),
        commands=CommandRegistry(COMMANDS),
        song_reader=PathOnlySongReader(),
        song_player=SongPlayer(player, LyricsService([]), skip_wait),
    )
