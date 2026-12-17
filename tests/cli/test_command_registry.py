"""Tests del registro de comandos."""
from lyrish.cli.commands.catalog import COMMANDS
from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.commands.exit_command import EXIT_COMMAND
from lyrish.cli.commands.help_command import HELP_COMMAND
from lyrish.cli.languages.catalog import LANGUAGES

REGISTRY = CommandRegistry(COMMANDS, LANGUAGES)


def test_find_by_alias() -> None:
    assert REGISTRY.find("/?") == HELP_COMMAND


def test_finds_names_of_every_language() -> None:
    assert REGISTRY.find("/AYUDA") == HELP_COMMAND
    assert REGISTRY.find("/help") == HELP_COMMAND


def test_find_unknown_returns_none() -> None:
    assert REGISTRY.find("/nada") is None


def test_closest_name() -> None:
    assert REGISTRY.closest_name("/sali") == "/salir"


def test_starting_with_matches_aliases() -> None:
    assert REGISTRY.starting_with("/ex") == (EXIT_COMMAND,)


def test_names_are_unique_within_a_language() -> None:
    for language in LANGUAGES:
        names = [name for command in COMMANDS for name in command.in_language(language.texts).names]
        assert len(names) == len(set(names))


def test_no_name_belongs_to_two_commands() -> None:
    owners: dict[str, set[int]] = {}
    for language in LANGUAGES:
        for index, command in enumerate(COMMANDS):
            for name in command.in_language(language.texts).names:
                owners.setdefault(name, set()).add(index)
    assert all(len(commands) == 1 for commands in owners.values())
