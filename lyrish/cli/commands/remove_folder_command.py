"""Comando /quitar: quita de la biblioteca una carpeta de música guardada."""
from lyrish.cli.commands.command import Command
from lyrish.cli.number_choice import ask_for_choice, pick_by_number
from lyrish.cli.session import Session
from lyrish.cli.views.folder_list_view import render_folder_list


def _remove_folder(session: Session, arguments: str) -> None:
    terminal = session.terminal
    texts = terminal.texts
    folders = session.library.folders()
    if not folders:
        terminal.info(texts.no_saved_folders)
        return
    if arguments:
        folder = pick_by_number(terminal, folders, arguments)
    else:
        terminal.show(render_folder_list(folders, texts))
        folder = ask_for_choice(terminal, folders, texts.folder_to_remove_question)
    if folder is None:
        return
    session.library.remove_folder(folder)
    terminal.success(texts.folder_removed.format(folder=folder))


REMOVE_FOLDER_COMMAND = Command(text=lambda texts: texts.remove_folder_command, handler=_remove_folder)
