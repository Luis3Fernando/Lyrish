"""Bucle interactivo: lee lo que escribe el usuario y lo despacha."""
from prompt_toolkit import PromptSession
from prompt_toolkit.formatted_text import FormattedText
from prompt_toolkit.history import InMemoryHistory

from lyrish.cli.commands.clear_command import show_welcome
from lyrish.cli.completer import LyrishCompleter
from lyrish.cli.dispatcher import handle_input
from lyrish.cli.session import Session
from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.welcome_view import render_farewell

PROMPT_NAME = "lyrish"
PROMPT_SYMBOL = "❯ "


def run_shell(session: Session) -> None:
    prompt = PromptSession(history=InMemoryHistory(), completer=_completer(session))
    show_welcome(session)

    while session.running:
        try:
            text = prompt.prompt(lambda: _prompt_message(session.terminal.theme))
        except KeyboardInterrupt:
            continue
        except EOFError:
            break
        _handle_without_closing(session, text)

    session.terminal.show(render_farewell(session.terminal.texts))


def _handle_without_closing(session: Session, text: str) -> None:
    try:
        handle_input(session, text)
    except KeyboardInterrupt:
        session.terminal.show("")
        session.terminal.info(session.terminal.texts.cancelled)


def _completer(session: Session) -> LyrishCompleter:
    return LyrishCompleter(session.commands, lambda: session.terminal.language)


def _prompt_message(theme: ColorTheme) -> FormattedText:
    return FormattedText([(f"bold {theme.brand}", PROMPT_NAME), ("", " "), (theme.brand, PROMPT_SYMBOL)])
