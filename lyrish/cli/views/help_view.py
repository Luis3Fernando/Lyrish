"""Tabla de comandos con sus alias y atajos de teclado, en el idioma activo."""
from typing import Iterable

from rich.console import Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from lyrish.cli.commands.command import Command
from lyrish.cli.languages.models import Texts
from lyrish.cli.views.layout import TABLE_PADDING, framed_panel

TIP_SEPARATOR = "  ·  "


def render_help(commands: Iterable[Command], texts: Texts) -> Panel:
    return framed_panel(Group(_commands_table(commands, texts), _keyboard_tips(texts)), title=texts.help_title)


def _commands_table(commands: Iterable[Command], texts: Texts) -> Table:
    table = Table(box=None, show_header=True, header_style="accent", padding=TABLE_PADDING)
    table.add_column(texts.command_header, style="brand", no_wrap=True)
    table.add_column(texts.aliases_header, style="muted")
    table.add_column(texts.description_header, style="text")
    for command in commands:
        text = command.in_language(texts)
        table.add_row(Text(text.signature), Text(", ".join(text.aliases)), Text(text.description))
    return table


def _keyboard_tips(texts: Texts) -> Text:
    return Text.assemble(
        ("\n♪ ", "accent"),
        (f"{texts.paste_tip}\n", "text"),
        ("⌨ ", "accent"),
        ("Tab", "brand"), (f" {texts.tab_tip}{TIP_SEPARATOR}", "muted"),
        ("Ctrl+C", "brand"), (f" {texts.cancel_tip}{TIP_SEPARATOR}", "muted"),
        ("Ctrl+D", "brand"), (f" {texts.exit_tip}", "muted"),
    )
