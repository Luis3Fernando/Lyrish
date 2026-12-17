"""Comando /carpeta: lista las carpetas de música guardadas o agrega una nueva."""
from lyrish.cli.commands.command import Command
from lyrish.cli.session import Session
from lyrish.cli.user_path import parse_user_path
from lyrish.cli.views.folder_list_view import render_folder_list


def _manage_folders(session: Session, arguments: str) -> None:
    if not arguments:
        _list_folders(session)
        return
    texts = session.terminal.texts
    folder = parse_user_path(arguments)
    if not folder.is_dir():
        session.terminal.error(texts.folder_not_found.format(folder=folder))
        return
    song_count = session.library.add_folder(folder.resolve())
    session.terminal.success(texts.folder_saved.format(count=song_count, folder=folder.resolve()))


def _list_folders(session: Session) -> None:
    texts = session.terminal.texts
    folders = session.library.folders()
    if not folders:
        session.terminal.info(texts.no_folders_yet.format(command=texts.folder_command.signature))
        return
    session.terminal.show(render_folder_list(folders, texts))


FOLDER_COMMAND = Command(text=lambda texts: texts.folder_command, handler=_manage_folders)
