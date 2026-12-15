"""Comando /menu: muestra las canciones que ya se reprodujeron."""
from lyrish.cli.commands.command import Command
from lyrish.cli.session import Session


def _show_menu(session: Session, arguments: str) -> None:
    session.terminal.info("Aún no hay canciones en el historial.")


MENU_COMMAND = Command(
    name="/menu",
    description="Canciones que ya reprodujiste",
    handler=_show_menu,
    aliases=("/historial",),
)
