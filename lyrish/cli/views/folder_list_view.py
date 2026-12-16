"""Lista de carpetas de música guardadas."""
from pathlib import Path
from typing import Iterable

from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from lyrish.cli.views.layout import TABLE_PADDING, framed_panel

FOLDER_MARKER = "▸"


def render_folder_list(folders: Iterable[Path]) -> Panel:
    table = Table(box=None, show_header=False, padding=TABLE_PADDING)
    table.add_column(style="accent", no_wrap=True)
    table.add_column(style="text")
    for folder in folders:
        table.add_row(FOLDER_MARKER, Text(str(folder)))
    return framed_panel(table, title="Carpetas de música")
