"""Decide qué hacer con lo que escribe el usuario: ejecutar un comando o abrir una canción."""
from lyrish.cli.commands.command import COMMAND_PREFIX
from lyrish.cli.commands.help_command import HELP_COMMAND
from lyrish.cli.session import Session
from lyrish.cli.song_opener import open_song


def handle_input(session: Session, text: str) -> None:
    text = text.strip()
    if not text:
        return
    if text.startswith(COMMAND_PREFIX):
        _run_command(session, text)
        return
    open_song(session, text)


def _run_command(session: Session, text: str) -> None:
    name, _, arguments = text.partition(" ")
    command = session.commands.find(name)
    if command is None:
        _report_unknown_command(session, name)
        return
    command.handler(session, arguments.strip())


def _report_unknown_command(session: Session, name: str) -> None:
    closest = session.commands.closest_name(name)
    hint = f"¿Quisiste decir {closest}?" if closest else f"Escribe {HELP_COMMAND.name} para ver los comandos."
    session.terminal.error(f"Comando desconocido: {name}. {hint}")
