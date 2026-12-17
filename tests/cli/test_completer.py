"""Tests del autocompletado del prompt."""
from prompt_toolkit.completion import CompleteEvent
from prompt_toolkit.document import Document

from lyrish.cli.commands.catalog import COMMANDS
from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.completer import LyrishCompleter
from lyrish.cli.languages.catalog import LANGUAGES
from lyrish.cli.languages.english import ENGLISH
from lyrish.cli.languages.models import Language
from lyrish.cli.languages.spanish import SPANISH

REGISTRY = CommandRegistry(COMMANDS, LANGUAGES)


def _completions(text: str, language: Language = SPANISH) -> list[str]:
    completer = LyrishCompleter(REGISTRY, lambda: language)
    return [completion.text for completion in completer.get_completions(Document(text), CompleteEvent())]


def test_completes_command_names() -> None:
    assert _completions("/t") == ["/tema"]


def test_completes_names_in_the_active_language() -> None:
    assert _completions("/t", ENGLISH) == ["/theme"]


def test_completes_theme_names() -> None:
    assert _completions("/tema m") == ["minimal", "matrix"]


def test_completes_language_codes() -> None:
    assert _completions("/idioma e") == ["es", "en"]


def test_command_without_arguments_has_no_suggestions() -> None:
    assert _completions("/salir a") == []
