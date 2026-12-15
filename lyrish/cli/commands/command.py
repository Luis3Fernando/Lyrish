"""Modelo de un comando de la terminal y de las sugerencias para sus argumentos."""
from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Callable

if TYPE_CHECKING:
    from lyrish.cli.session import Session

COMMAND_PREFIX = "/"


@dataclass(frozen=True)
class ArgumentSuggestion:
    value: str
    description: str


CommandHandler = Callable[["Session", str], None]
ArgumentSuggester = Callable[[], tuple[ArgumentSuggestion, ...]]


def no_argument_suggestions() -> tuple[ArgumentSuggestion, ...]:
    return ()


@dataclass(frozen=True)
class Command:
    name: str
    description: str
    handler: CommandHandler
    aliases: tuple[str, ...] = ()
    usage: str = ""
    suggest_arguments: ArgumentSuggester = no_argument_suggestions

    @property
    def names(self) -> tuple[str, ...]:
        return (self.name, *self.aliases)

    @property
    def signature(self) -> str:
        return f"{self.name} {self.usage}" if self.usage else self.name
