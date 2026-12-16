"""Estado de la sesión interactiva: la terminal, los comandos, la biblioteca, la configuración, el lector, el reproductor y si la app sigue abierta."""
from dataclasses import dataclass

from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.song_player import SongPlayer
from lyrish.cli.terminal import Terminal
from lyrish.modules.library.service import LibraryService
from lyrish.modules.settings.interfaces import SettingsStore
from lyrish.modules.songs.interfaces import SongReader


@dataclass
class Session:
    terminal: Terminal
    commands: CommandRegistry
    library: LibraryService
    settings: SettingsStore
    song_reader: SongReader
    song_player: SongPlayer
    running: bool = True
