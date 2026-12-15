"""Pantalla de bienvenida y mensaje de despedida."""
from rich.console import Group
from rich.text import Text

from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.banner_view import render_banner
from lyrish.cli.views.layout import INDENT


def render_welcome(theme: ColorTheme, available_width: int, help_command_name: str) -> Group:
    hint = Text.from_markup(
        f"{INDENT}[muted]Pega la ruta de una canción o escribe[/muted] "
        f"[accent]{help_command_name}[/accent][muted] para ver los comandos.[/muted]\n"
    )
    return Group(render_banner(theme, available_width), hint)


def render_farewell() -> Text:
    return Text.from_markup(
        f"\n{INDENT}[brand]♪[/brand] [muted]Gracias por usar Lyrish. ¡Hasta la próxima![/muted]\n"
    )
