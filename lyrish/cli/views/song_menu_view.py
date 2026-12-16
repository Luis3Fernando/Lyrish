"""Menú numerado de canciones de la biblioteca, marcando las que sonaron hace poco."""
from typing import Sequence

from rich.console import Group
from rich.table import Table
from rich.text import Text

from lyrish.cli.views.layout import INDENT, TABLE_PADDING, framed_panel
from lyrish.modules.library.models import LibraryEntry

RECENT_MARKER = "↺"
NOT_RECENT_MARKER = ""


def render_song_menu(entries: Sequence[LibraryEntry], hidden_count: int, filter_usage: str) -> Group:
    table = Table(box=None, show_header=False, padding=TABLE_PADDING)
    table.add_column(style="accent", justify="right", no_wrap=True)
    table.add_column(style="muted", no_wrap=True)
    table.add_column(style="text")
    table.add_column(style="muted")
    for number, entry in enumerate(entries, start=1):
        marker = RECENT_MARKER if entry.is_recent else NOT_RECENT_MARKER
        table.add_row(str(number), marker, Text(entry.path.stem), Text(entry.path.parent.name))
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
