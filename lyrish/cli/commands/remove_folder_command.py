"""Comando /quitar: quita de la biblioteca una carpeta de música guardada."""
from lyrish.cli.commands.command import Command
from lyrish.cli.number_choice import ask_for_choice, pick_by_number
from lyrish.cli.session import Session
from lyrish.cli.views.folder_list_view import render_folder_list


def _remove_folder(session: Session, arguments: str) -> None:
    terminal = session.terminal
    folders = session.library.folders()
    if not folders:
        terminal.info("No tienes carpetas guardadas.")
        return
    if arguments:
        folder = pick_by_number(terminal, folders, arguments)
    else:
        terminal.show(render_folder_list(folders, REMOVE_FOLDER_COMMAND.signature))
        folder = ask_for_choice(terminal, folders, "Número de la carpeta a quitar (Enter para volver):")
    if folder is None:
        return
    session.library.remove_folder(folder)
    terminal.success(f"Quité la carpeta {folder}. Las canciones que ya reprodujiste siguen en tu historial.")


REMOVE_FOLDER_COMMAND = Command(
    name="/quitar",
    description="Quita una carpeta de tu biblioteca",
    handler=_remove_folder,
    aliases=("/quitar-carpeta",),
    usage="[número]",
)
