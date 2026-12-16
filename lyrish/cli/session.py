"""Estado de la sesión interactiva: la terminal, los comandos, el reproductor y si la app sigue abierta."""
from dataclasses import dataclass

from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.song_player import SongPlayer
from lyrish.cli.terminal import Terminal


@dataclass
class Session:
    terminal: Terminal
    commands: CommandRegistry
    song_player: SongPlayer
    running: bool = True
