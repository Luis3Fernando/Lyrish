"""Lista de temas con su muestra de colores, marcando el activo."""
from typing import Iterable

from rich.console import Group
from rich.table import Table
from rich.text import Text

from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import INDENT, TABLE_PADDING, framed_panel

CURRENT_MARKER = "▶"
OTHER_MARKER = " "
SWATCH_BLOCK = "██"


def render_theme_list(themes: Iterable[ColorTheme], current: ColorTheme, change_usage: str) -> Group:
    table = Table(box=None, show_header=False, padding=TABLE_PADDING)
    table.add_column(no_wrap=True)
    table.add_column(no_wrap=True)
    table.add_column()
    for theme in themes:
        table.add_row(_theme_name(theme, theme == current), _swatch(theme), Text(theme.description, style="muted"))
    hint = Text.from_markup(f"{INDENT}[muted]Usa[/muted] [accent]{change_usage}[/accent] [muted]para cambiarlo.[/muted]")
    return Group(framed_panel(table, title="Temas"), hint)


def _theme_name(theme: ColorTheme, is_current: bool) -> Text:
    marker = CURRENT_MARKER if is_current else OTHER_MARKER
    return Text(f"{marker} {theme.name}", style="brand" if is_current else "text")


def _swatch(theme: ColorTheme) -> Text:
    swatch = Text()
    for color in theme.gradient:
        swatch.append(SWATCH_BLOCK, style=color)
    return swatch
