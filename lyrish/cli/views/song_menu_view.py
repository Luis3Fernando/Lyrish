"""Menú numerado de canciones con su título y artista, marcando las que sonaron hace poco."""
from dataclasses import dataclass
from typing import Sequence

from rich.console import Group
from rich.table import Table
from rich.text import Text

from lyrish.cli.views.layout import INDENT, TABLE_PADDING, framed_panel
from lyrish.modules.songs.models import Song

RECENT_MARKER = "↺"
NOT_RECENT_MARKER = ""


@dataclass(frozen=True)
class MenuRow:
    song: Song
    is_recent: bool


def render_song_menu(rows: Sequence[MenuRow], hidden_count: int, filter_usage: str) -> Group:
    table = Table(box=None, show_header=False, padding=TABLE_PADDING)
    table.add_column(style="accent", justify="right", no_wrap=True)
    table.add_column(style="muted", no_wrap=True)
    table.add_column(style="text")
    table.add_column(style="muted")
    for number, row in enumerate(rows, start=1):
        marker = RECENT_MARKER if row.is_recent else NOT_RECENT_MARKER
        table.add_row(str(number), marker, Text(row.song.name), Text(_artist_or_folder(row.song)))
    menu = framed_panel(table, title="Biblioteca")
    if not hidden_count:
        return Group(menu)
    hint = Text.assemble(
        INDENT,
        (f"Hay {hidden_count} más. Usa ", "muted"),
        (filter_usage, "accent"),
        (" para filtrar.", "muted"),
    )
    return Group(menu, hint)


def _artist_or_folder(song: Song) -> str:
    return song.artist or song.path.parent.name
