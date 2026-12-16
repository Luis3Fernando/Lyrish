"""Abre y reproduce una canción a partir de la ruta que pegó el usuario."""
from pathlib import Path

from lyrish.cli.session import Session
from lyrish.modules.lyrics.models import Song
from lyrish.modules.playback.audio_formats import SUPPORTED_AUDIO_EXTENSIONS, is_supported_audio

QUOTE_CHARACTERS = "\"'"


def open_song(session: Session, raw_path: str) -> None:
    path = Path(raw_path.strip().strip(QUOTE_CHARACTERS)).expanduser()
    if not path.is_file():
        session.terminal.error(f"No encontré el archivo: {path}")
        return
    if not is_supported_audio(path):
        session.terminal.warning(f"Formato no soportado. Usa: {', '.join(SUPPORTED_AUDIO_EXTENSIONS)}")
        return
    session.song_player.play(session.terminal, Song(path.resolve()))
