"""Comando /ayuda: lista los comandos disponibles."""
from lyrish.cli.commands.command import Command
from lyrish.cli.session import Session
from lyrish.cli.views.help_view import render_help


def _show_help(session: Session, arguments: str) -> None:
    session.terminal.show(render_help(session.commands, session.terminal.texts))


HELP_COMMAND = Command(text=lambda texts: texts.help_command, handler=_show_help)
