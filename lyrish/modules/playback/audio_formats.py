"""Reglas sobre los formatos de audio que Lyrish puede reproducir."""
from pathlib import Path

SUPPORTED_AUDIO_EXTENSIONS = (".mp3", ".wav", ".ogg", ".flac")


def is_supported_audio(path: Path) -> bool:
    return path.suffix.lower() in SUPPORTED_AUDIO_EXTENSIONS
