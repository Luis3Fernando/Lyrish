"""Selector de opciones con las flechas del teclado: Enter elige, Esc o Ctrl+C vuelven sin elegir."""
from typing import Sequence

from prompt_toolkit.formatted_text import FormattedText
from prompt_toolkit.key_binding import KeyBindings, KeyPressEvent
from prompt_toolkit.shortcuts import choice
from prompt_toolkit.styles import Style

from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import ChoiceLabel

SELECTED_SYMBOL = "❯"
CANCEL_KEYS = ("escape", "c-c")


def pick_with_arrows(
    message: ChoiceLabel, labels: Sequence[ChoiceLabel], default_index: int, theme: ColorTheme
) -> int | None:
    return choice(
        message=FormattedText(list(message)),
        options=[(index, FormattedText(list(label))) for index, label in enumerate(labels)],
        default=default_index,
        symbol=SELECTED_SYMBOL,
        style=Style.from_dict({"selected-option": f"bold {theme.brand}", "input-selection": theme.text}),
        enable_interrupt=False,
        key_bindings=_cancel_bindings(),
    )


def _cancel_bindings() -> KeyBindings:
    bindings = KeyBindings()
    for key in CANCEL_KEYS:
        bindings.add(key, eager=True)(_cancel)
    return bindings


def _cancel(event: KeyPressEvent) -> None:
    event.app.exit(result=None)
