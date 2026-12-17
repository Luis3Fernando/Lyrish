"""Elegir una opción de una lista numerada por un número ya escrito."""
from typing import Sequence, TypeVar

from lyrish.cli.terminal import Terminal

Option = TypeVar("Option")


def pick_by_number(terminal: Terminal, options: Sequence[Option], answer: str) -> Option | None:
    if not answer:
        return None
    index = int(answer) - 1 if answer.isdigit() else -1
    if 0 <= index < len(options):
        return options[index]
    terminal.warning(terminal.texts.choose_number.format(count=len(options)))
    return None
