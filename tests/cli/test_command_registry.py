"""Tests del registro de comandos."""
from lyrish.cli.commands.catalog import COMMANDS
from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.commands.exit_command import EXIT_COMMAND
from lyrish.cli.commands.help_command import HELP_COMMAND

REGISTRY = CommandRegistry(COMMANDS)


def test_find_by_alias() -> None:
    assert REGISTRY.find("/HELP") == HELP_COMMAND


def test_find_unknown_returns_none() -> None:
    assert REGISTRY.find("/nada") is None


def test_closest_name() -> None:
    assert REGISTRY.closest_name("/sali") == "/salir"


def test_starting_with_matches_aliases() -> None:
    assert REGISTRY.starting_with("/ex") == (EXIT_COMMAND,)


def test_command_names_are_unique() -> None:
    names = [name for command in COMMANDS for name in command.names]
    assert len(names) == len(set(names))
