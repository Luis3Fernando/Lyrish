"""Comando /limpiar: limpia la pantalla y vuelve a mostrar la bienvenida."""
from lyrish.cli.commands.command import Command
from lyrish.cli.commands.help_command import HELP_COMMAND
from lyrish.cli.session import Session
from lyrish.cli.views.welcome_view import render_welcome


def show_welcome(session: Session) -> None:
    terminal = session.terminal
    terminal.clear()
    terminal.show(render_welcome(terminal.theme, terminal.width, HELP_COMMAND.name))


def _clear_screen(session: Session, arguments: str) -> None:
    show_welcome(session)


CLEAR_COMMAND = Command(
    name="/limpiar",
    description="Limpia la pantalla",
    handler=_clear_screen,
    aliases=("/cls",),
)
