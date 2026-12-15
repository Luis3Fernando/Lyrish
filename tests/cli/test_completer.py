"""Tests del autocompletado del prompt."""
from prompt_toolkit.completion import CompleteEvent
from prompt_toolkit.document import Document

from lyrish.cli.commands.catalog import COMMANDS
from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.completer import LyrishCompleter

COMPLETER = LyrishCompleter(CommandRegistry(COMMANDS))


def _completions(text: str) -> list[str]:
    return [completion.text for completion in COMPLETER.get_completions(Document(text), CompleteEvent())]


def test_completes_command_names() -> None:
    assert _completions("/t") == ["/tema"]


def test_completes_theme_names() -> None:
    assert _completions("/tema m") == ["minimal", "matrix"]


def test_command_without_arguments_has_no_suggestions() -> None:
    assert _completions("/salir a") == []
