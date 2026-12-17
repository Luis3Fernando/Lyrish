"""Lista numerada de carpetas de música guardadas, con una pista para quitar una."""
from pathlib import Path
from typing import Iterable

from rich.console import Group
from rich.table import Table
from rich.text import Text

from lyrish.cli.languages.models import Texts
from lyrish.cli.views.layout import TABLE_PADDING, command_hint, framed_panel


def render_folder_list(folders: Iterable[Path], texts: Texts) -> Group:
    table = Table(box=None, show_header=False, padding=TABLE_PADDING)
    table.add_column(style="accent", justify="right", no_wrap=True)
    table.add_column(style="text")
    for number, folder in enumerate(folders, start=1):
        table.add_row(str(number), Text(str(folder)))
    hint = command_hint(texts.remove_folder_hint, texts.remove_folder_command.signature)
    return Group(framed_panel(table, title=texts.folders_title), hint)
