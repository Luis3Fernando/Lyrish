"""Autocompletado del prompt."""
from prompt_toolkit.completion import Completer, Completion, PathCompleter

from lyrish.cli.commands import COMMANDS
from lyrish.cli.themes import THEMES


class LyrishCompleter(Completer):
    """Completa comandos al escribir '/', nombres de tema tras '/tema' y rutas en otro caso."""

    def __init__(self):
        self._paths = PathCompleter(expanduser=True)

    def get_completions(self, document, complete_event):
        text = document.text_before_cursor

        if not text.startswith("/"):
            yield from self._paths.get_completions(document, complete_event)
            return

        if " " not in text:
            for cmd in COMMANDS:
                if cmd.name.startswith(text.lower()):
                    yield Completion(cmd.name, start_position=-len(text), display_meta=cmd.description)
            return

        command, _, arg = text.partition(" ")
        if command.lower() == "/tema":
            for name, theme in THEMES.items():
                if name.startswith(arg.lower()):
                    yield Completion(name, start_position=-len(arg), display_meta=theme["description"])
