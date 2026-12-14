"""Reglas sobre archivos de audio."""
import os

SUPPORTED_EXTENSIONS = (".mp3", ".wav", ".ogg", ".flac")


def is_supported_audio(path):
    return os.path.splitext(path)[1].lower() in SUPPORTED_EXTENSIONS
