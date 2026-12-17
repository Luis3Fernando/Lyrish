"""Registro de comandos: busca por su nombre o alias en cualquier idioma y sugiere el nombre más parecido."""
import difflib
from typing import Iterable, Iterator

from lyrish.cli.commands.command import Command
from lyrish.cli.languages.models import Language

SUGGESTION_LIMIT = 1


class CommandRegistry:
    def __init__(self, commands: Iterable[Command], languages: Iterable[Language]) -> None:
        self._commands = tuple(commands)
        self._by_name = {
            name: command
            for language in languages
            for command in self._commands
            for name in command.in_language(language.texts).names
        }

    def __iter__(self) -> Iterator[Command]:
        return iter(self._commands)

    def find(self, name: str) -> Command | None:
        return self._by_name.get(name.lower())

    def closest_name(self, name: str) -> str | None:
        matches = difflib.get_close_matches(name.lower(), self._by_name, n=SUGGESTION_LIMIT)
        return matches[0] if matches else None

    def starting_with(self, prefix: str) -> tuple[Command, ...]:
        lowered = prefix.lower()
        matching = {command for name, command in self._by_name.items() if name.startswith(lowered)}
        return tuple(command for command in self._commands if command in matching)
