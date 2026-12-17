"""Comando /limpiar: limpia la pantalla y vuelve a mostrar la bienvenida."""
from lyrish.cli.commands.command import Command
from lyrish.cli.session import Session
from lyrish.cli.views.welcome_view import render_welcome


def show_welcome(session: Session) -> None:
    terminal = session.terminal
    terminal.clear()
    terminal.show(render_welcome(terminal.theme, terminal.width, terminal.texts))


def _clear_screen(session: Session, arguments: str) -> None:
    show_welcome(session)


CLEAR_COMMAND = Command(text=lambda texts: texts.clear_command, handler=_clear_screen)
