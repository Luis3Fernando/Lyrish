"""Comando /carpeta: lista las carpetas de música guardadas o agrega una nueva."""
from lyrish.cli.commands.command import Command
from lyrish.cli.commands.remove_folder_command import REMOVE_FOLDER_COMMAND
from lyrish.cli.session import Session
from lyrish.cli.user_path import parse_user_path
from lyrish.cli.views.folder_list_view import render_folder_list


def _manage_folders(session: Session, arguments: str) -> None:
    if not arguments:
        _list_folders(session)
        return
    folder = parse_user_path(arguments)
    if not folder.is_dir():
        session.terminal.error(f"No encontré la carpeta: {folder}")
        return
    song_count = session.library.add_folder(folder.resolve())
    session.terminal.success(f"Carpeta guardada con {song_count} canciones: {folder.resolve()}")


def _list_folders(session: Session) -> None:
    folders = session.library.folders()
    if not folders:
        session.terminal.info(f"Aún no guardaste carpetas. Usa {FOLDER_COMMAND.signature} para agregar una.")
        return
    session.terminal.show(render_folder_list(folders, REMOVE_FOLDER_COMMAND.signature))


FOLDER_COMMAND = Command(
    name="/carpeta",
    description="Lista tus carpetas de música o agrega una",
    handler=_manage_folders,
    aliases=("/carpetas",),
    usage="[ruta]",
)
