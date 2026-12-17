"""Piezas compartidas por los tests: una sesión con la salida capturada y adaptadores falsos."""
from io import StringIO

import pytest
from rich.console import Console

from lyrish.cli.commands.catalog import COMMANDS
from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.languages.catalog import DEFAULT_LANGUAGE, LANGUAGES
from lyrish.cli.session import Session
from lyrish.cli.song_player import SongPlayer
from lyrish.cli.terminal import Terminal
from lyrish.cli.themes.catalog import DEFAULT_THEME
from lyrish.modules.library.service import LibraryService
from lyrish.modules.lyrics.service import LyricsService
from tests.fakes import (
    FakePlayer,
    FixedLoudnessReader,
    FakeSongScanner,
    InMemoryLibraryStore,
    InMemorySettingsStore,
    PathOnlySongReader,
    ScriptedKeyboard,
    skip_wait,
)

TEST_CONSOLE_WIDTH = 120


@pytest.fixture
def output() -> StringIO:
    return StringIO()


@pytest.fixture
def player() -> FakePlayer:
    return FakePlayer()


@pytest.fixture
def keyboard() -> ScriptedKeyboard:
    return ScriptedKeyboard()


@pytest.fixture
def library_store() -> InMemoryLibraryStore:
    return InMemoryLibraryStore()


@pytest.fixture
def scanner() -> FakeSongScanner:
    return FakeSongScanner()


@pytest.fixture
def settings_store() -> InMemorySettingsStore:
    return InMemorySettingsStore()


@pytest.fixture
def session(
    output: StringIO,
    player: FakePlayer,
    keyboard: ScriptedKeyboard,
    library_store: InMemoryLibraryStore,
    scanner: FakeSongScanner,
    settings_store: InMemorySettingsStore,
) -> Session:
    console = Console(file=output, width=TEST_CONSOLE_WIDTH, color_system=None)
    return Session(
        terminal=Terminal(console, DEFAULT_THEME, DEFAULT_LANGUAGE, keyboard),
        commands=CommandRegistry(COMMANDS, LANGUAGES),
        library=LibraryService(library_store, scanner),
        settings=settings_store,
        song_reader=PathOnlySongReader(),
        song_player=SongPlayer(player, LyricsService([]), FixedLoudnessReader(), skip_wait),
    )
