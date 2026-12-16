"""Fuente de letras: busca la letra sincronizada en LRCLIB por título y artista, o por el nombre del archivo."""
from lyrish.modules.lyrics.interfaces import JsonHttpClient
from lyrish.modules.lyrics.lrc_parser import parse_lrc
from lyrish.modules.lyrics.lrclib_search import pick_synced_lyrics, search_params
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song

LRCLIB_SEARCH_URL = "https://lrclib.net/api/search"


class LrclibSource:
    def __init__(self, http: JsonHttpClient) -> None:
        self._http = http

    def find(self, song: Song) -> list[LyricLine] | None:
        results = self._http.get_json(LRCLIB_SEARCH_URL, search_params(song))
        synced_lyrics = pick_synced_lyrics(results, song.duration_seconds)
        return parse_lrc(synced_lyrics) if synced_lyrics else None
