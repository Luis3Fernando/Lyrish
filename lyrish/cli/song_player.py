"""Reproduce una canción mostrando su letra sincronizada hasta que termina o se cancela."""
from typing import Callable

from lyrish.cli.languages.models import Texts
from lyrish.cli.terminal import LiveUpdate, Terminal
from lyrish.cli.views.now_playing_view import render_now_playing
from lyrish.modules.lyrics.lyric_timeline import locate_line
from lyrish.modules.lyrics.models import LyricLine, LyricPosition
from lyrish.modules.lyrics.service import LyricsService
from lyrish.modules.playback.interfaces import PlaybackError, Player
from lyrish.modules.songs.models import Song

FRAME_SECONDS = 0.04

Wait = Callable[[float], None]


class SongPlayer:
    def __init__(self, player: Player, lyrics: LyricsService, wait: Wait) -> None:
        self._player = player
        self._lyrics = lyrics
        self._wait = wait

    def play(self, terminal: Terminal, song: Song) -> None:
        texts = terminal.texts
        try:
            with terminal.working(texts.searching_lyrics.format(song=song.name)):
                lines = self._lyrics.find_lyrics(song)
            self._player.play(song.path)
            with terminal.live() as show:
                self._follow_until_finished(show, song, lines, texts)
            terminal.success(texts.song_finished.format(song=song.name))
        except PlaybackError as error:
            terminal.error(texts.playback_failed.format(song=song.name, error=error))
        except KeyboardInterrupt:
            terminal.info(texts.song_stopped.format(song=song.name))
        finally:
            self._player.stop()

    def _follow_until_finished(
        self, show: LiveUpdate, song: Song, lines: list[LyricLine] | None, texts: Texts
    ) -> None:
        while self._player.is_playing():
            elapsed_seconds = self._player.elapsed_seconds()
            show(render_now_playing(song, _position(lines, elapsed_seconds), elapsed_seconds, texts))
            self._wait(FRAME_SECONDS)


def _position(lines: list[LyricLine] | None, elapsed_seconds: float) -> LyricPosition | None:
    return locate_line(lines, elapsed_seconds) if lines else None
