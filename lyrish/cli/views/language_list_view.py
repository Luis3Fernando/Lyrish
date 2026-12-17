"""Lista de idiomas con su código, marcando el activo."""
from typing import Iterable

from rich.console import Group
from rich.table import Table
from rich.text import Text

from lyrish.cli.languages.models import Language
from lyrish.cli.views.layout import TABLE_PADDING, command_hint, framed_panel
from lyrish.cli.views.marked_name import marked_name


def render_language_list(languages: Iterable[Language], current: Language) -> Group:
    texts = current.texts
    table = Table(box=None, show_header=False, padding=TABLE_PADDING)
    table.add_column(no_wrap=True)
    table.add_column(style="muted", no_wrap=True)
    for language in languages:
        table.add_row(marked_name(language.code, language == current), Text(language.name))
    hint = command_hint(texts.change_language_hint, texts.language_command.signature)
    return Group(framed_panel(table, title=texts.languages_title), hint)
