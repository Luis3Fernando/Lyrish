"""Pantalla de reproducción: la letra alrededor de la línea actual y el avance de la canción."""
from rich.console import Group, RenderableType
from rich.panel import Panel
from rich.text import Text

from lyrish.cli.languages.models import Texts
from lyrish.cli.views.interlude_view import render_equalizer, render_interlude
from lyrish.cli.views.layout import framed_panel
from lyrish.modules.lyrics.lyric_gap import find_gap
from lyrish.modules.lyrics.models import LyricLine, LyricPosition
from lyrish.modules.lyrics.typing_reveal import visible_characters
from lyrish.modules.songs.models import Song

TYPING_CURSOR = "▌"
EMPTY_LINE = LyricLine(0.0, "")
STOP_KEY = "Ctrl+C"
BAR_WIDTH = 30
BAR_FILLED = "━"
BAR_EMPTY = "─"
SECONDS_PER_MINUTE = 60
CENTER = "center"


def render_now_playing(
    song: Song, position: LyricPosition | None, elapsed_seconds: float, level: float | None, texts: Texts
) -> Panel:
    content = Group(
        _artist(song.artist),
        _lyrics(position, elapsed_seconds, level, texts.no_lyrics),
        Text(),
        _progress(elapsed_seconds, song.duration_seconds),
        _stop_hint(texts.stops_song),
    )
    return framed_panel(content, title=song.name, expand=True)


def format_clock(seconds: float) -> str:
    minutes, remaining_seconds = divmod(int(seconds), SECONDS_PER_MINUTE)
    return f"{minutes}:{remaining_seconds:02d}"


def _artist(artist: str | None) -> RenderableType:
    if not artist:
        return Group()
    return Text(f"{artist}\n", style="accent", justify=CENTER)


def _lyrics(
    position: LyricPosition | None, elapsed_seconds: float, level: float | None, no_lyrics: str
) -> RenderableType:
    if position is None:
        return Group(render_equalizer(elapsed_seconds, level), Text(), Text(no_lyrics, style="muted", justify=CENTER))
    gap = find_gap(position, elapsed_seconds)
    if gap is not None:
        return Group(Text(), render_interlude(gap, elapsed_seconds, level), Text())
    return Group(
        _previous_line(position.previous),
        _current_line(position, elapsed_seconds),
        Text(),
    )


def _previous_line(line: LyricLine | None) -> Text:
    return Text(line.text if line else "", style="muted", justify=CENTER)


def _current_line(position: LyricPosition, elapsed_seconds: float) -> Text:
    line = position.current or EMPTY_LINE
    shown = visible_characters(position, elapsed_seconds)
    if shown >= len(line.text):
        return Text(line.text, style="brand", justify=CENTER)
    return Text.assemble((line.text[:shown], "brand"), (TYPING_CURSOR, "accent"), justify=CENTER)


def _progress(elapsed_seconds: float, duration_seconds: float | None) -> Text:
    elapsed = format_clock(elapsed_seconds)
    if not duration_seconds:
        return Text(elapsed, style="muted", justify=CENTER)
    filled = round(min(elapsed_seconds / duration_seconds, 1.0) * BAR_WIDTH)
    return Text.assemble(
        (BAR_FILLED * filled, "accent"),
        (BAR_EMPTY * (BAR_WIDTH - filled), "muted"),
        (f"  {elapsed} / {format_clock(duration_seconds)}", "muted"),
        justify=CENTER,
    )


def _stop_hint(stops_song: str) -> Text:
    return Text.assemble((STOP_KEY, "brand"), (f" {stops_song}", "muted"), justify=CENTER)
