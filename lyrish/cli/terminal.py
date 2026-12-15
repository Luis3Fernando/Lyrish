"""Consola de la app: dibuja vistas y mensajes con el tema activo."""
from rich.console import Console, RenderableType
from rich.markup import escape

from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import INDENT


class Terminal:
    def __init__(self, console: Console, theme: ColorTheme) -> None:
        self._console = console
        self._theme = theme
        console.push_theme(theme.to_rich_theme())

    @property
    def theme(self) -> ColorTheme:
        return self._theme

    @property
    def width(self) -> int:
        return self._console.width

    def change_theme(self, theme: ColorTheme) -> None:
        self._console.pop_theme()
        self._console.push_theme(theme.to_rich_theme())
        self._theme = theme

    def show(self, renderable: RenderableType) -> None:
        self._console.print(renderable)

    def clear(self) -> None:
        self._console.clear()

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
