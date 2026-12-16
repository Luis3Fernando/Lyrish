"""Tests de la lectura de campos de texto en etiquetas de distintos formatos."""
from lyrish.modules.songs.tag_fields import ARTIST_KEYS, LYRICS_KEYS, TITLE_KEYS, find_text


class FakeId3Frame:
    def __init__(self, text: list[str] | str) -> None:
        self.text = text


def test_reads_id3_frame_first_value() -> None:
    tags = [("TPE1", FakeId3Frame(["Artista", "Invitado"]))]
    assert find_text(tags, ARTIST_KEYS) == "Artista"


def test_reads_id3_lyrics_frame_with_language_suffix() -> None:
    tags = [("USLT::spa", FakeId3Frame("[00:01.00]Hola"))]
    assert find_text(tags, LYRICS_KEYS) == "[00:01.00]Hola"


def test_reads_vorbis_comment_ignoring_case() -> None:
    assert find_text([("TITLE", ["Canción"])], TITLE_KEYS) == "Canción"


def test_reads_mp4_atom() -> None:
    assert find_text([("©nam", ["Canción"])], TITLE_KEYS) == "Canción"


def test_skips_blank_values() -> None:
    assert find_text([("title", ["  "]), ("©nam", ["Real"])], TITLE_KEYS) == "Real"


def test_missing_field_returns_none() -> None:
    assert find_text([("album", ["Disco"])], TITLE_KEYS) is None
