"""Comando /tema: lista los temas de color o cambia al indicado y lo recuerda para la próxima vez."""
from dataclasses import replace

from lyrish.cli.commands.clear_command import show_welcome
from lyrish.cli.commands.command import ArgumentSuggestion, Command
from lyrish.cli.session import Session
from lyrish.cli.themes.catalog import THEMES, find_theme
from lyrish.cli.views.theme_list_view import render_theme_list


def _change_theme(session: Session, arguments: str) -> None:
    terminal = session.terminal
    if not arguments:
        terminal.show(render_theme_list(THEMES, terminal.theme, THEME_COMMAND.signature))
        return

    theme = find_theme(arguments)
    if theme is None:
        available = ", ".join(theme.name for theme in THEMES)
        terminal.error(f"No existe el tema '{arguments}'. Disponibles: {available}")
        return

    terminal.change_theme(theme)
    session.settings.save(replace(session.settings.load(), theme=theme.name))
    show_welcome(session)
    terminal.success(f"Tema '{theme.name}' activado.")


def _theme_suggestions() -> tuple[ArgumentSuggestion, ...]:
    return tuple(ArgumentSuggestion(theme.name, theme.description) for theme in THEMES)


THEME_COMMAND = Command(
    name="/tema",
    description="Lista los temas o cambia al indicado",
    handler=_change_theme,
    usage="[nombre]",
    suggest_arguments=_theme_suggestions,
)
