"""Tests de los formatos de audio soportados."""
from pathlib import Path

from lyrish.modules.playback.audio_formats import is_supported_audio


def test_supported_extension_ignores_case() -> None:
    assert is_supported_audio(Path("Canción.MP3"))


def test_unsupported_extension() -> None:
    assert not is_supported_audio(Path("letra.lrc"))
