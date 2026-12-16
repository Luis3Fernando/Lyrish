"""Comando /menu: muestra la biblioteca con títulos de las etiquetas, filtra con una búsqueda y reproduce la elegida."""
from lyrish.cli.commands.command import Command
from lyrish.cli.commands.folder_command import FOLDER_COMMAND
from lyrish.cli.number_choice import ask_for_choice
from lyrish.cli.session import Session
from lyrish.cli.song_opener import play_file
from lyrish.cli.views.song_menu_view import MenuRow, render_song_menu

MENU_LIMIT = 30


def _show_menu(session: Session, arguments: str) -> None:
    entries = session.library.search(arguments)
    if not entries:
        _report_empty(session, arguments)
        return
    rows = [MenuRow(session.song_reader.read(entry.path), entry.is_recent) for entry in entries[:MENU_LIMIT]]
    session.terminal.show(render_song_menu(rows, len(entries) - len(rows), MENU_COMMAND.signature))
    chosen = ask_for_choice(session.terminal, rows, "Número de la canción (Enter para volver):")
    if chosen is not None:
        play_file(session, chosen.song.path)


def _report_empty(session: Session, query: str) -> None:
    if query:
        session.terminal.info(f"Ninguna canción coincide con '{query}'.")
        return
    session.terminal.info(
        f"Tu biblioteca está vacía. Pega la ruta de una canción o agrega una carpeta con {FOLDER_COMMAND.signature}."
    )


MENU_COMMAND = Command(
    name="/menu",
    description="Elige una canción de tu biblioteca (las recientes primero)",
    handler=_show_menu,
    aliases=("/historial", "/biblioteca"),
    usage="[búsqueda]",
)
