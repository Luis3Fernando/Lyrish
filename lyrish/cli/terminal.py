"""Consola de la app: dibuja vistas y mensajes con el tema y el idioma activos."""
from contextlib import contextmanager
from functools import partial
from typing import Callable, Iterator

from rich.console import Console, RenderableType
from rich.live import Live
from rich.markup import escape
from rich.text import Text

from lyrish.cli.languages.models import Language, Texts
from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import INDENT

LiveUpdate = Callable[[RenderableType], None]
ReadLine = Callable[[], str]


class Terminal:
    def __init__(self, console: Console, theme: ColorTheme, language: Language, read_line: ReadLine) -> None:
        self._console = console
        self._theme = theme
        self._language = language
        self._read_line = read_line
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

    def ask(self, question: str) -> str:
        self._console.print(f"{INDENT}[accent]?[/accent] [text]{escape(question)}[/text] ", end="")
        try:
            return self._read_line().strip()
        except EOFError:
            return ""

    def info(self, message: str) -> None:
        self._show_message("accent", "›", message)

    def success(self, message: str) -> None:
        self._show_message("success", "✔", message)

    def warning(self, message: str) -> None:
        self._show_message("warning", "!", message)

    def error(self, message: str) -> None:
        self._show_message("error", "✖", message)

    def _show_message(self, style: str, symbol: str, message: str) -> None:
        self._console.print(f"{INDENT}[{style}]{symbol}[/{style}] [text]{escape(message)}[/text]")
