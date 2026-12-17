"""Comando /idioma: elige el idioma de la interfaz con las flechas, o cambia al indicado, y lo recuerda para la próxima vez."""
from dataclasses import replace

from lyrish.cli.commands.clear_command import show_welcome
from lyrish.cli.commands.command import ArgumentSuggestion, Command
from lyrish.cli.languages.catalog import LANGUAGES, find_language
from lyrish.cli.languages.models import Language
from lyrish.cli.session import Session
from lyrish.cli.views.language_choices_view import language_choices


def _change_language(session: Session, arguments: str) -> None:
    language = _language_named(session, arguments) if arguments else _language_from_choice(session)
    if language is None:
        return
    session.terminal.change_language(language)
    session.settings.save(replace(session.settings.load(), language=language.code))
    show_welcome(session)
    session.terminal.success(language.texts.language_activated)


def _language_from_choice(session: Session) -> Language | None:
    terminal = session.terminal
    labels = language_choices(LANGUAGES, terminal.theme)
    return terminal.choose(terminal.texts.language_question, LANGUAGES, labels, current=terminal.language)


def _language_named(session: Session, name: str) -> Language | None:
    language = find_language(name)
    if language is None:
        available = ", ".join(language.code for language in LANGUAGES)
        session.terminal.error(session.terminal.texts.unknown_language.format(name=name, available=available))
    return language


def _language_suggestions(language: Language) -> tuple[ArgumentSuggestion, ...]:
    return tuple(ArgumentSuggestion(option.code, option.name) for option in LANGUAGES)


LANGUAGE_COMMAND = Command(
    text=lambda texts: texts.language_command,
    handler=_change_language,
    suggest_arguments=_language_suggestions,
)
