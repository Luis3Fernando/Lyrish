"""Comando /salir: cierra Lyrish."""
from lyrish.cli.commands.command import Command
from lyrish.cli.session import Session


def _exit(session: Session, arguments: str) -> None:
    session.running = False


EXIT_COMMAND = Command(
    name="/salir",
    description="Cierra Lyrish",
    handler=_exit,
    aliases=("/exit", "/q"),
)
