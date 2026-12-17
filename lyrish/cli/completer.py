"""Autocompletado del prompt: nombres de comando en el idioma activo, sus argumentos y rutas de archivos."""
from typing import Callable, Iterator

from prompt_toolkit.completion import CompleteEvent, Completer, Completion, PathCompleter
from prompt_toolkit.document import Document

from lyrish.cli.commands.command import COMMAND_PREFIX
from lyrish.cli.commands.command_registry import CommandRegistry
from lyrish.cli.languages.models import Language

ActiveLanguage = Callable[[], Language]


class LyrishCompleter(Completer):
    def __init__(self, commands: CommandRegistry, active_language: ActiveLanguage) -> None:
        self._commands = commands
        self._active_language = active_language
        self._paths = PathCompleter(expanduser=True)

    def get_completions(self, document: Document, complete_event: CompleteEvent) -> Iterator[Completion]:
        text = document.text_before_cursor
        if not text.startswith(COMMAND_PREFIX):
            yield from self._paths.get_completions(document, complete_event)
            return

        name, separator, argument = text.partition(" ")
        if not separator:
            yield from self._complete_command_names(name)
            return
        yield from self._complete_arguments(name, argument)

    def _complete_command_names(self, prefix: str) -> Iterator[Completion]:
        texts = self._active_language().texts
        for command in self._commands.starting_with(prefix):
            text = command.in_language(texts)
            yield Completion(text.name, start_position=-len(prefix), display_meta=text.description)

    def _complete_arguments(self, name: str, argument: str) -> Iterator[Completion]:
        command = self._commands.find(name)
        if command is None:
            return
        for suggestion in command.suggest_arguments(self._active_language()):
            if suggestion.value.startswith(argument.lower()):
                yield Completion(suggestion.value, start_position=-len(argument), display_meta=suggestion.description)
