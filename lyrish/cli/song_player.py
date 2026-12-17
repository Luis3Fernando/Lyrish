"""Reproduce una canción mostrando su letra sincronizada y su volumen hasta que termina o se cancela."""
from dataclasses import dataclass
from typing import Callable

from lyrish.cli.languages.models import Texts
from lyrish.cli.terminal import LiveUpdate, Terminal
from lyrish.cli.views.now_playing_view import render_now_playing
from lyrish.modules.lyrics.lyric_timeline import locate_line
from lyrish.modules.lyrics.models import LyricLine, LyricPosition
from lyrish.modules.lyrics.service import LyricsService
from lyrish.modules.playback.interfaces import PlaybackError, Player
from lyrish.modules.songs.models import Song
from lyrish.modules.visualizer.interfaces import LoudnessReader
from lyrish.modules.visualizer.loudness_level import level_at
from lyrish.modules.visualizer.models import LoudnessProfile

FRAME_SECONDS = 0.04

Wait = Callable[[float], None]


@dataclass(frozen=True)
class Soundtrack:
    lines: list[LyricLine] | None
    loudness: LoudnessProfile | None

    def position(self, elapsed_seconds: float) -> LyricPosition | None:
        return locate_line(self.lines, elapsed_seconds) if self.lines else None

    def level(self, elapsed_seconds: float) -> float | None:
        return level_at(self.loudness, elapsed_seconds) if self.loudness else None


class SongPlayer:
    def __init__(self, player: Player, lyrics: LyricsService, loudness: LoudnessReader, wait: Wait) -> None:
        self._player = player
        self._lyrics = lyrics
        self._loudness = loudness
        self._wait = wait

    def play(self, terminal: Terminal, song: Song) -> None:
        texts = terminal.texts
        try:
            with terminal.working(texts.searching_lyrics.format(song=song.name)):
                soundtrack = Soundtrack(self._lyrics.find_lyrics(song), self._loudness.read(song.path))
            self._player.play(song.path)
            with terminal.live() as show:
                self._follow_until_finished(show, song, soundtrack, texts)
            terminal.success(texts.song_finished.format(song=song.name))
        except PlaybackError as error:
            terminal.error(texts.playback_failed.format(song=song.name, error=error))
        except KeyboardInterrupt:
            terminal.info(texts.song_stopped.format(song=song.name))
        finally:
            self._player.stop()

    def _follow_until_finished(self, show: LiveUpdate, song: Song, soundtrack: Soundtrack, texts: Texts) -> None:
        while self._player.is_playing():
            elapsed_seconds = self._player.elapsed_seconds()
            level = soundtrack.level(elapsed_seconds)
            show(render_now_playing(song, soundtrack.position(elapsed_seconds), elapsed_seconds, level, texts))
            self._wait(FRAME_SECONDS)
