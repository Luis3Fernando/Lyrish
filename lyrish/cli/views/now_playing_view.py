"""Pantalla de reproducción: la letra alrededor de la línea actual y el avance de la canción."""
from rich.console import Group, RenderableType
from rich.panel import Panel
from rich.text import Text

from lyrish.cli.views.layout import framed_panel
from lyrish.modules.lyrics.models import LyricLine, LyricPosition
from lyrish.modules.songs.models import Song

TITLE_SYMBOL = "♪"
WAITING_SYMBOL = "♪"
NO_LYRICS_MESSAGE = "Letra no disponible para esta canción"
BAR_WIDTH = 30
BAR_FILLED = "━"
BAR_EMPTY = "─"
SECONDS_PER_MINUTE = 60
CENTER = "center"


def render_now_playing(song: Song, position: LyricPosition | None, elapsed_seconds: float) -> Panel:
    content = Group(
        _artist(song.artist),
        _lyrics(position),
        Text(),
        _progress(elapsed_seconds, song.duration_seconds),
        _stop_hint(),
    )
    return framed_panel(content, title=f"{TITLE_SYMBOL} {song.name}", expand=True)


def format_clock(seconds: float) -> str:
    minutes, remaining_seconds = divmod(int(seconds), SECONDS_PER_MINUTE)
    return f"{minutes}:{remaining_seconds:02d}"


def _artist(artist: str | None) -> RenderableType:
    if not artist:
        return Group()
    return Text(f"{artist}\n", style="accent", justify=CENTER)


def _lyrics(position: LyricPosition | None) -> RenderableType:
    if position is None:
        return Text(NO_LYRICS_MESSAGE, style="muted", justify=CENTER)
    return Group(
        _surrounding_line(position.previous),
        _current_line(position.current),
        _surrounding_line(position.upcoming),
    )


def _surrounding_line(line: LyricLine | None) -> Text:
    return Text(line.text if line else "", style="muted", justify=CENTER)


def _current_line(line: LyricLine | None) -> Text:
    text = line.text if line and line.text else WAITING_SYMBOL
    return Text(text, style="brand", justify=CENTER)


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


def _stop_hint() -> Text:
    return Text.assemble(("Ctrl+C", "brand"), (" detiene la canción", "muted"), justify=CENTER)
