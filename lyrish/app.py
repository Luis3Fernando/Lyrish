"""Punto de composición: crea las piezas de la app y las conecta."""
from rich.console import Console

from lyrish.cli.commands.catalog import COMMANDS
from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.session import Session
from lyrish.cli.shell import run_shell
from lyrish.cli.terminal import Terminal
from lyrish.cli.themes.catalog import DEFAULT_THEME


def main() -> None:
    terminal = Terminal(Console(), DEFAULT_THEME)
    session = Session(terminal=terminal, commands=CommandRegistry(COMMANDS))
    run_shell(session)
