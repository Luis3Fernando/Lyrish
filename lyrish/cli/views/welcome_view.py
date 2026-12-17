"""Pantalla de bienvenida y mensaje de despedida."""
from rich.console import Group
from rich.text import Text

from lyrish.cli.languages.models import Texts
from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.banner_view import render_banner
from lyrish.cli.views.layout import INDENT, command_hint

FAREWELL_SYMBOL = "♪"


def render_welcome(theme: ColorTheme, available_width: int, texts: Texts) -> Group:
    hint = command_hint(texts.welcome_hint, texts.help_command.name)
    return Group(render_banner(theme, available_width, texts.banner_subtitle), hint, Text())


def render_farewell(texts: Texts) -> Text:
    return Text.assemble("\n", INDENT, (FAREWELL_SYMBOL, "brand"), " ", (texts.farewell, "muted"), "\n")
