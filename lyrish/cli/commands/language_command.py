"""Comando /idioma: lista los idiomas de la interfaz o cambia al indicado y lo recuerda para la próxima vez."""
from dataclasses import replace

from lyrish.cli.commands.clear_command import show_welcome
from lyrish.cli.commands.command import ArgumentSuggestion, Command
from lyrish.cli.languages.catalog import LANGUAGES, find_language
from lyrish.cli.languages.models import Language
from lyrish.cli.session import Session
from lyrish.cli.views.language_list_view import render_language_list


def _change_language(session: Session, arguments: str) -> None:
    terminal = session.terminal
    if not arguments:
        terminal.show(render_language_list(LANGUAGES, terminal.language))
        return

    language = find_language(arguments)
    if language is None:
        available = ", ".join(language.code for language in LANGUAGES)
        terminal.error(terminal.texts.unknown_language.format(name=arguments, available=available))
        return

    terminal.change_language(language)
    session.settings.save(replace(session.settings.load(), language=language.code))
    show_welcome(session)
    terminal.success(language.texts.language_activated)


def _language_suggestions(language: Language) -> tuple[ArgumentSuggestion, ...]:
    return tuple(ArgumentSuggestion(option.code, option.name) for option in LANGUAGES)


LANGUAGE_COMMAND = Command(
    text=lambda texts: texts.language_command,
    handler=_change_language,
    suggest_arguments=_language_suggestions,
)
