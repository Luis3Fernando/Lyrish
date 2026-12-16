"""Tests de la fuente LRCLIB con un cliente HTTP falso."""
from pathlib import Path
from typing import Mapping

from lyrish.modules.lyrics.adapters.lrclib_source import LRCLIB_SEARCH_URL, LrclibSource
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song

SONG = Song(Path("x.mp3"), title="Canción", artist="Artista", duration_seconds=180.0)


class FakeHttpClient:
    def __init__(self, response: object | None) -> None:
        self.response = response
        self.requests: list[tuple[str, Mapping[str, str]]] = []

    def get_json(self, url: str, params: Mapping[str, str]) -> object | None:
        self.requests.append((url, params))
        return self.response


def test_returns_synced_lyrics_from_search() -> None:
    http = FakeHttpClient([{"syncedLyrics": "[00:01.00]Hola", "duration": 180}])
    assert LrclibSource(http).find(SONG) == [LyricLine(1.0, "Hola")]
    assert http.requests == [(LRCLIB_SEARCH_URL, {"track_name": "Canción", "artist_name": "Artista"})]


def test_network_failure_returns_none() -> None:
    assert LrclibSource(FakeHttpClient(None)).find(SONG) is None


def test_only_plain_lyrics_returns_none() -> None:
    http = FakeHttpClient([{"syncedLyrics": None, "plainLyrics": "Hola", "duration": 180}])
    assert LrclibSource(http).find(SONG) is None
