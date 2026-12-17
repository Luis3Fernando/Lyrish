"""Consola de la app: dibuja vistas y mensajes con el tema y el idioma activos, y deja elegir opciones con las flechas."""
from contextlib import contextmanager
from functools import partial
from typing import Callable, Iterator, Sequence, TypeVar

from rich.console import Console, RenderableType
from rich.live import Live
from rich.markup import escape
from rich.text import Text

from lyrish.cli.languages.models import Language, Texts
from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import INDENT, ChoiceLabel

LiveUpdate = Callable[[RenderableType], None]
PickOption = Callable[[ChoiceLabel, Sequence[ChoiceLabel], int, ColorTheme], int | None]
Option = TypeVar("Option")

QUESTION_SYMBOL = "? "


class Terminal:
    def __init__(self, console: Console, theme: ColorTheme, language: Language, pick_option: PickOption) -> None:
        self._console = console
        self._theme = theme
        self._language = language
        self._pick_option = pick_option
        console.push_theme(theme.to_rich_theme())

    @property
    def theme(self) -> ColorTheme:
        return self._theme

    @property
    def language(self) -> Language:
        return self._language

    @property
    def texts(self) -> Texts:
        return self._language.texts

    @property
    def width(self) -> int:
        return self._console.width

    def change_theme(self, theme: ColorTheme) -> None:
        self._console.pop_theme()
        self._console.push_theme(theme.to_rich_theme())
        self._theme = theme

    def change_language(self, language: Language) -> None:
        self._language = language

    def show(self, renderable: RenderableType) -> None:
        self._console.print(renderable)

    def clear(self) -> None:
        self._console.clear()

    @contextmanager
    def live(self) -> Iterator[LiveUpdate]:
        with Live(console=self._console, auto_refresh=False, transient=True) as display:
            yield partial(display.update, refresh=True)

    @contextmanager
    def working(self, message: str) -> Iterator[None]:
        with self._console.status(Text(message, style="muted"), spinner_style="accent"):
            yield

    def choose(
        self, question: str, options: Sequence[Option], labels: Sequence[ChoiceLabel], current: Option | None = None
    ) -> Option | None:
        default_index = options.index(current) if current in options else 0
        index = self._pick_option(self._choice_message(question), labels, default_index, self._theme)
        return None if index is None else options[index]

    def info(self, message: str) -> None:
        self._show_message("accent", "›", message)

    def success(self, message: str) -> None:
        self._show_message("success", "✔", message)

    def warning(self, message: str) -> None:
        self._show_message("warning", "!", message)

    def error(self, message: str) -> None:
        self._show_message("error", "✖", message)

    def _choice_message(self, question: str) -> ChoiceLabel:
        theme = self._theme
        return (
            (f"bold {theme.accent}", QUESTION_SYMBOL),
            (theme.text, question),
            ("", "\n"),
            (theme.muted, self.texts.choice_hint),
        )

    def _show_message(self, style: str, symbol: str, message: str) -> None:
        self._console.print(f"{INDENT}[{style}]{symbol}[/{style}] [text]{escape(message)}[/text]")
