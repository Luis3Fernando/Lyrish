"""Punto de composición: crea las piezas de la app y las conecta."""
import os
import time
from pathlib import Path

from rich.console import Console

from lyrish.cli.arrow_picker import pick_with_arrows
from lyrish.cli.commands.catalog import COMMANDS
from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.languages.catalog import LANGUAGES, language_or_default
from lyrish.cli.session import Session
from lyrish.cli.shell import run_shell
from lyrish.cli.song_player import SongPlayer
from lyrish.cli.terminal import Terminal
from lyrish.cli.themes.catalog import theme_or_default
from lyrish.modules.library.adapters.document_library_store import DocumentLibraryStore
from lyrish.modules.library.adapters.filesystem_song_scanner import FileSystemSongScanner
from lyrish.modules.library.service import LibraryService
from lyrish.modules.lyrics.adapters.embedded_lyrics_source import EmbeddedLyricsSource
from lyrish.modules.lyrics.adapters.file_lyrics_library import FileLyricsLibrary
from lyrish.modules.lyrics.adapters.local_lrc_source import LocalLrcSource
from lyrish.modules.lyrics.adapters.lrclib_source import LrclibSource
from lyrish.modules.lyrics.adapters.urllib_json_client import UrllibJsonClient
from lyrish.modules.lyrics.saving_lyrics_source import SavingLyricsSource
from lyrish.modules.lyrics.service import LyricsService
from lyrish.modules.playback.adapters.pygame_player import PygamePlayer
from lyrish.modules.playback.audio_formats import is_supported_audio
from lyrish.modules.playback.playback_clock import PlaybackClock
from lyrish.modules.settings.adapters.document_settings_store import DocumentSettingsStore
from lyrish.modules.songs.adapters.mutagen_song_reader import MutagenSongReader
from lyrish.modules.storage.adapters.json_file import JsonFile
from lyrish.modules.visualizer.adapters.pygame_loudness_reader import PygameLoudnessReader

APP_FOLDER_NAME = "Lyrish"
LYRICS_FOLDER_NAME = "lyrics"
LIBRARY_FILE_NAME = "library.json"
SETTINGS_FILE_NAME = "settings.json"
WINDOWS_DATA_VARIABLE = "APPDATA"
FALLBACK_DATA_FOLDER = ".config"


def main() -> None:
    data_folder = _user_data_folder()
    settings = DocumentSettingsStore(JsonFile(data_folder / SETTINGS_FILE_NAME))
    saved = settings.load()
    song_player = SongPlayer(
        player=PygamePlayer(PlaybackClock(time.monotonic)),
        lyrics=_lyrics_service(data_folder / LYRICS_FOLDER_NAME),
        loudness=PygameLoudnessReader(),
        wait=time.sleep,
    )
    session = Session(
        terminal=Terminal(Console(), theme_or_default(saved.theme), language_or_default(saved.language), pick_with_arrows),
        commands=CommandRegistry(COMMANDS, LANGUAGES),
        library=LibraryService(
            DocumentLibraryStore(JsonFile(data_folder / LIBRARY_FILE_NAME)),
            FileSystemSongScanner(is_supported_audio),
        ),
        settings=settings,
        song_reader=MutagenSongReader(),
        song_player=song_player,
    )
    run_shell(session)


def _lyrics_service(library_folder: Path) -> LyricsService:
    library = FileLyricsLibrary(library_folder)
    return LyricsService([
        LocalLrcSource(),
        EmbeddedLyricsSource(),
        library,
        SavingLyricsSource(LrclibSource(UrllibJsonClient()), library),
    ])


def _user_data_folder() -> Path:
    windows_data = os.environ.get(WINDOWS_DATA_VARIABLE)
    base_folder = Path(windows_data) if windows_data else Path.home() / FALLBACK_DATA_FOLDER
    return base_folder / APP_FOLDER_NAME
