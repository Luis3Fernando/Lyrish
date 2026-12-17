"""Decide qué hacer con lo que escribe el usuario: ejecutar un comando o abrir una canción."""
from lyrish.cli.commands.command import COMMAND_PREFIX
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
    texts = session.terminal.texts
    closest = session.commands.closest_name(name)
    hint = texts.did_you_mean.format(name=closest) if closest else texts.see_commands.format(command=texts.help_command.name)
    session.terminal.error(texts.unknown_command.format(name=name, hint=hint))
