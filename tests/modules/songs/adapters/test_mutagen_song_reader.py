"""Tests del lector de etiquetas con mutagen, sobre un WAV mudo generado en el momento."""
import struct
import wave
from pathlib import Path

from mutagen.id3 import TIT2, TPE1, USLT
from mutagen.wave import WAVE

from lyrish.modules.songs.adapters.mutagen_song_reader import MutagenSongReader
from lyrish.modules.songs.models import Song

SAMPLE_RATE = 8000
DURATION_SECONDS = 2
UTF8_ENCODING = 3
SILENT_SAMPLE = struct.pack("<h", 0)


def _silent_wav(path: Path) -> Path:
    with wave.open(str(path), "wb") as audio:
        audio.setnchannels(1)
        audio.setsampwidth(len(SILENT_SAMPLE))
        audio.setframerate(SAMPLE_RATE)
        audio.writeframes(SILENT_SAMPLE * SAMPLE_RATE * DURATION_SECONDS)
    return path


def test_reads_tags_duration_and_embedded_lyrics(tmp_path: Path) -> None:
    path = _silent_wav(tmp_path / "pista.wav")
    audio = WAVE(path)
    audio.add_tags()
    audio.tags.add(TIT2(encoding=UTF8_ENCODING, text="Canción"))
    audio.tags.add(TPE1(encoding=UTF8_ENCODING, text="Artista"))
    audio.tags.add(USLT(encoding=UTF8_ENCODING, lang="spa", desc="", text="[00:01.00]Hola"))
    audio.save()
    assert MutagenSongReader().read(path) == Song(path, "Canción", "Artista", DURATION_SECONDS, "[00:01.00]Hola")


def test_without_tags_keeps_duration(tmp_path: Path) -> None:
    path = _silent_wav(tmp_path / "pista.wav")
    assert MutagenSongReader().read(path) == Song(path, duration_seconds=DURATION_SECONDS)


def test_unreadable_file_returns_only_path(tmp_path: Path) -> None:
    path = tmp_path / "rota.mp3"
    path.write_bytes(b"no es audio")
    assert MutagenSongReader().read(path) == Song(path)
