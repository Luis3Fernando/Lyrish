"""Comando /menu: muestra la biblioteca con títulos de las etiquetas, filtra con una búsqueda y reproduce la elegida."""
from lyrish.cli.commands.command import Command
from lyrish.cli.number_choice import ask_for_choice
from lyrish.cli.session import Session
from lyrish.cli.song_opener import play_file
from lyrish.cli.views.song_menu_view import MenuRow, render_song_menu

MENU_LIMIT = 30


def _show_menu(session: Session, arguments: str) -> None:
    texts = session.terminal.texts
    entries = session.library.search(arguments)
    if not entries:
        _report_empty(session, arguments)
        return
    rows = [MenuRow(session.song_reader.read(entry.path), entry.is_recent) for entry in entries[:MENU_LIMIT]]
    session.terminal.show(render_song_menu(rows, len(entries) - len(rows), texts))
    chosen = ask_for_choice(session.terminal, rows, texts.song_question)
    if chosen is not None:
        play_file(session, chosen.song.path)


def _report_empty(session: Session, query: str) -> None:
    texts = session.terminal.texts
    if query:
        session.terminal.info(texts.no_song_matches.format(query=query))
        return
    session.terminal.info(texts.empty_library.format(command=texts.folder_command.signature))


MENU_COMMAND = Command(text=lambda texts: texts.menu_command, handler=_show_menu)
