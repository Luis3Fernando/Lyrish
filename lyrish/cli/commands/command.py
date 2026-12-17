"""Modelo de un comando de la terminal y de las sugerencias para sus argumentos."""
from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Callable

from lyrish.cli.languages.models import CommandText, Language, Texts

if TYPE_CHECKING:
    from lyrish.cli.session import Session

COMMAND_PREFIX = "/"


@dataclass(frozen=True)
class ArgumentSuggestion:
    value: str
    description: str


CommandHandler = Callable[["Session", str], None]
CommandTextSelector = Callable[[Texts], CommandText]
ArgumentSuggester = Callable[[Language], tuple[ArgumentSuggestion, ...]]


def no_argument_suggestions(language: Language) -> tuple[ArgumentSuggestion, ...]:
    return ()


@dataclass(frozen=True)
class Command:
    text: CommandTextSelector
    handler: CommandHandler
    suggest_arguments: ArgumentSuggester = no_argument_suggestions

    def in_language(self, texts: Texts) -> CommandText:
        return self.text(texts)
