"""Comando /ayuda: lista los comandos disponibles."""
from lyrish.cli.commands.command import Command
from lyrish.cli.session import Session
from lyrish.cli.views.help_view import render_help


def _show_help(session: Session, arguments: str) -> None:
    session.terminal.show(render_help(session.commands))


HELP_COMMAND = Command(
    name="/ayuda",
    description="Muestra esta lista de comandos",
    handler=_show_help,
    aliases=("/help", "/?"),
)
