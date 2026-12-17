"""Comando /tema: elige un tema de color con las flechas, o cambia al indicado, y lo recuerda para la próxima vez."""
from dataclasses import replace

from lyrish.cli.commands.clear_command import show_welcome
from lyrish.cli.commands.command import ArgumentSuggestion, Command
from lyrish.cli.languages.models import Language
from lyrish.cli.session import Session
from lyrish.cli.themes.catalog import THEMES, find_theme
from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.theme_choices_view import theme_choices


def _change_theme(session: Session, arguments: str) -> None:
    theme = _theme_named(session, arguments) if arguments else _theme_from_choice(session)
    if theme is None:
        return
    terminal = session.terminal
    terminal.change_theme(theme)
    session.settings.save(replace(session.settings.load(), theme=theme.name))
    show_welcome(session)
    terminal.success(terminal.texts.theme_activated.format(name=theme.name))


def _theme_from_choice(session: Session) -> ColorTheme | None:
    terminal = session.terminal
    labels = theme_choices(THEMES, terminal.language, terminal.theme)
    return terminal.choose(terminal.texts.theme_question, THEMES, labels, current=terminal.theme)


def _theme_named(session: Session, name: str) -> ColorTheme | None:
    theme = find_theme(name)
    if theme is None:
        available = ", ".join(theme.name for theme in THEMES)
        session.terminal.error(session.terminal.texts.unknown_theme.format(name=name, available=available))
    return theme


def _theme_suggestions(language: Language) -> tuple[ArgumentSuggestion, ...]:
    return tuple(ArgumentSuggestion(theme.name, language.pick(theme.description)) for theme in THEMES)


THEME_COMMAND = Command(
    text=lambda texts: texts.theme_command,
    handler=_change_theme,
    suggest_arguments=_theme_suggestions,
)
