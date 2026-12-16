"""Tests de las reglas de búsqueda en LRCLIB."""
from pathlib import Path

from lyrish.modules.lyrics.lrclib_search import pick_synced_lyrics, search_params
from lyrish.modules.songs.models import Song


def _result(synced: str | None, duration: float) -> dict:
    return {"syncedLyrics": synced, "plainLyrics": "texto", "duration": duration, "instrumental": synced is None}


def test_searches_by_title_and_artist() -> None:
    song = Song(Path("x.mp3"), title="Canción", artist="Artista")
    assert search_params(song) == {"track_name": "Canción", "artist_name": "Artista"}


def test_searches_by_title_alone_without_artist() -> None:
    assert search_params(Song(Path("x.mp3"), title="Canción")) == {"track_name": "Canción"}


def test_without_tags_searches_by_file_name() -> None:
    assert search_params(Song(Path("musica/artista_-_cancion.mp3"))) == {"q": "artista - cancion"}


def test_without_duration_picks_first_synced_result() -> None:
    results = [_result(None, 200), _result("[00:01.00]A", 100), _result("[00:01.00]B", 200)]
    assert pick_synced_lyrics(results, None) == "[00:01.00]A"


def test_with_duration_picks_closest_within_tolerance() -> None:
    results = [_result("[00:01.00]Lejos", 150), _result("[00:01.00]Cerca", 201), _result("[00:01.00]Justo", 200)]
    assert pick_synced_lyrics(results, 200.4) == "[00:01.00]Justo"


def test_with_duration_rejects_results_too_far_off() -> None:
    assert pick_synced_lyrics([_result("[00:01.00]Otra versión", 230)], 200) is None


def test_unexpected_response_returns_none() -> None:
    assert pick_synced_lyrics({"message": "error"}, 200) is None
    assert pick_synced_lyrics(None, None) is None
