"""Comando /menu: muestra la biblioteca, filtra con una búsqueda y reproduce la canción elegida."""
from typing import Sequence

from lyrish.cli.commands.command import Command
from lyrish.cli.commands.folder_command import FOLDER_COMMAND
from lyrish.cli.session import Session
from lyrish.cli.song_opener import play_file
from lyrish.cli.views.song_menu_view import render_song_menu
from lyrish.modules.library.models import LibraryEntry

MENU_LIMIT = 30


def _show_menu(session: Session, arguments: str) -> None:
    entries = session.library.search(arguments)
    if not entries:
        _report_empty(session, arguments)
        return
    shown = entries[:MENU_LIMIT]
    session.terminal.show(render_song_menu(shown, len(entries) - len(shown), MENU_COMMAND.signature))
    answer = session.terminal.ask("Número de la canción (Enter para volver):")
    if not answer:
        return
    chosen = _chosen_entry(shown, answer)
    if chosen is None:
        session.terminal.warning(f"Elige un número del 1 al {len(shown)}.")
        return
    play_file(session, chosen.path)


def _report_empty(session: Session, query: str) -> None:
    if query:
        session.terminal.info(f"Ninguna canción coincide con '{query}'.")
        return
    session.terminal.info(
        f"Tu biblioteca está vacía. Pega la ruta de una canción o agrega una carpeta con {FOLDER_COMMAND.signature}."
    )


def _chosen_entry(entries: Sequence[LibraryEntry], answer: str) -> LibraryEntry | None:
    if not answer.isdigit():
        return None
    index = int(answer) - 1
    return entries[index] if 0 <= index < len(entries) else None


MENU_COMMAND = Command(
    name="/menu",
    description="Elige una canción de tu biblioteca (las recientes primero)",
    handler=_show_menu,
    aliases=("/historial", "/biblioteca"),
    usage="[búsqueda]",
)
