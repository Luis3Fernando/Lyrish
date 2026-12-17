"""Lista de temas con su muestra de colores, marcando el activo."""
from typing import Iterable

from rich.console import Group
from rich.table import Table
from rich.text import Text

from lyrish.cli.languages.models import Language
from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import TABLE_PADDING, command_hint, framed_panel
from lyrish.cli.views.marked_name import marked_name

SWATCH_BLOCK = "██"


def render_theme_list(themes: Iterable[ColorTheme], current: ColorTheme, language: Language) -> Group:
    texts = language.texts
    table = Table(box=None, show_header=False, padding=TABLE_PADDING)
    table.add_column(no_wrap=True)
    table.add_column(no_wrap=True)
    table.add_column()
    for theme in themes:
        description = Text(language.pick(theme.description), style="muted")
        table.add_row(marked_name(theme.name, theme == current), _swatch(theme), description)
    hint = command_hint(texts.change_theme_hint, texts.theme_command.signature)
    return Group(framed_panel(table, title=texts.themes_title), hint)


def _swatch(theme: ColorTheme) -> Text:
    swatch = Text()
    for color in theme.gradient:
        swatch.append(SWATCH_BLOCK, style=color)
    return swatch
