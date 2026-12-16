"""Abre y reproduce una canción, la recuerda en la biblioteca y avisa si el archivo no sirve."""
from pathlib import Path

from lyrish.cli.session import Session
from lyrish.cli.user_path import parse_user_path
from lyrish.modules.playback.audio_formats import SUPPORTED_AUDIO_EXTENSIONS, is_supported_audio


def open_song(session: Session, raw_path: str) -> None:
    play_file(session, parse_user_path(raw_path))


def play_file(session: Session, path: Path) -> None:
    if not path.is_file():
        session.terminal.error(f"No encontré el archivo: {path}")
        return
    if not is_supported_audio(path):
        session.terminal.warning(f"Formato no soportado. Usa: {', '.join(SUPPORTED_AUDIO_EXTENSIONS)}")
        return
    resolved = path.resolve()
    session.library.remember_played(resolved)
    session.song_player.play(session.terminal, session.song_reader.read(resolved))
