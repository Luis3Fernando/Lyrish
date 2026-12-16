"""Reglas de búsqueda en LRCLIB: qué preguntar por cada canción y qué resultado elegir."""
from lyrish.modules.songs.models import Song

DURATION_TOLERANCE_SECONDS = 2
FILE_NAME_WORD_SEPARATOR = "_"
WORD_SEPARATOR = " "


def search_params(song: Song) -> dict[str, str]:
    if not song.title:
        return {"q": song.path.stem.replace(FILE_NAME_WORD_SEPARATOR, WORD_SEPARATOR)}
    params = {"track_name": song.title}
    if song.artist:
        params["artist_name"] = song.artist
    return params


def pick_synced_lyrics(results: object, duration_seconds: float | None) -> str | None:
    if not isinstance(results, list):
        return None
    candidates = [result for result in results if isinstance(result, dict) and result.get("syncedLyrics")]
    if duration_seconds:
        candidates = _closest_in_duration(candidates, duration_seconds)
    return candidates[0]["syncedLyrics"] if candidates else None


def _closest_in_duration(candidates: list[dict], duration_seconds: float) -> list[dict]:
    timed = [candidate for candidate in candidates if isinstance(candidate.get("duration"), (int, float))]
    matching = [
        candidate for candidate in timed
        if abs(candidate["duration"] - duration_seconds) <= DURATION_TOLERANCE_SECONDS
    ]
    return sorted(matching, key=lambda candidate: abs(candidate["duration"] - duration_seconds))
