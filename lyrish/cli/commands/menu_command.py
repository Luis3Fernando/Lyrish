"""Comando /menu: elige con las flechas una canción de la biblioteca, con títulos de las etiquetas y filtrada por una búsqueda, y la reproduce."""
from lyrish.cli.commands.command import Command
from lyrish.cli.session import Session
from lyrish.cli.song_opener import play_file
from lyrish.cli.views.song_choices_view import MenuRow, render_hidden_songs_hint, song_choices

MENU_LIMIT = 30


def _show_menu(session: Session, arguments: str) -> None:
    terminal = session.terminal
    entries = session.library.search(arguments)
    if not entries:
        _report_empty(session, arguments)
        return
    rows = [MenuRow(session.song_reader.read(entry.path), entry.is_recent) for entry in entries[:MENU_LIMIT]]
    hidden_count = len(entries) - len(rows)
    if hidden_count:
        terminal.show(render_hidden_songs_hint(hidden_count, terminal.texts))
    chosen = terminal.choose(terminal.texts.song_question, rows, song_choices(rows, terminal.theme))
    if chosen is not None:
        play_file(session, chosen.song.path)


def _report_empty(session: Session, query: str) -> None:
    texts = session.terminal.texts
    if query:
        session.terminal.info(texts.no_song_matches.format(query=query))
        return
    session.terminal.info(texts.empty_library.format(command=texts.folder_command.signature))


MENU_COMMAND = Command(text=lambda texts: texts.menu_command, handler=_show_menu)
