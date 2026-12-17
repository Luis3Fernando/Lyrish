"""Comando /salir: cierra Lyrish."""
from lyrish.cli.commands.command import Command
from lyrish.cli.session import Session


def _exit(session: Session, arguments: str) -> None:
    session.running = False


EXIT_COMMAND = Command(text=lambda texts: texts.exit_command, handler=_exit)
