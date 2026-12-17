"""Comando /quitar: quita de la biblioteca una carpeta de música guardada, elegida con las flechas o por su número."""
from lyrish.cli.commands.command import Command
from lyrish.cli.number_choice import pick_by_number
from lyrish.cli.session import Session
from lyrish.cli.views.folder_choices_view import folder_choices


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
        folder = terminal.choose(texts.folder_to_remove_question, folders, folder_choices(folders, terminal.theme))
    if folder is None:
        return
    session.library.remove_folder(folder)
    terminal.success(texts.folder_removed.format(folder=folder))


REMOVE_FOLDER_COMMAND = Command(text=lambda texts: texts.remove_folder_command, handler=_remove_folder)
