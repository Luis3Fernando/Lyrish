"""Estado de la sesión interactiva: la terminal, los comandos y si la app sigue abierta."""
from dataclasses import dataclass

from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.terminal import Terminal


@dataclass
class Session:
    terminal: Terminal
    commands: CommandRegistry
    running: bool = True
