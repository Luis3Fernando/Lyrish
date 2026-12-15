"""Ficha de la canción que el usuario abrió."""
from pathlib import Path

from rich.console import Group
from rich.table import Table
from rich.text import Text

from lyrish.cli.views.layout import COMPACT_TABLE_PADDING, INDENT, framed_panel


def render_song_detected(path: Path) -> Group:
    details = Table(box=None, show_header=False, padding=COMPACT_TABLE_PADDING)
    details.add_column(style="muted", no_wrap=True)
    details.add_column(style="text")
    details.add_row("Canción", Text(path.stem, style="accent"))
    details.add_row("Formato", Text(path.suffix.lstrip(".").upper()))
    details.add_row("Carpeta", Text(str(path.parent)))
    note = Text.from_markup(f"{INDENT}[muted]La reproducción con letra llega en el siguiente paso.[/muted]")
    return Group(framed_panel(details, title="♪ Canción detectada"), note)
