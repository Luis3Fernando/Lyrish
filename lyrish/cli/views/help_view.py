"""Tabla de comandos con sus alias y atajos de teclado."""
from typing import Iterable

from rich.console import Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from lyrish.cli.commands.command import Command
from lyrish.cli.views.layout import TABLE_PADDING, framed_panel


def render_help(commands: Iterable[Command]) -> Panel:
    return framed_panel(Group(_commands_table(commands), _keyboard_tips()), title="Comandos")


def _commands_table(commands: Iterable[Command]) -> Table:
    table = Table(box=None, show_header=True, header_style="accent", padding=TABLE_PADDING)
    table.add_column("Comando", style="brand", no_wrap=True)
    table.add_column("Alias", style="muted")
    table.add_column("Descripción", style="text")
    for command in commands:
        table.add_row(Text(command.signature), Text(", ".join(command.aliases)), Text(command.description))
    return table


def _keyboard_tips() -> Text:
    return Text.assemble(
        ("\n♪ ", "accent"),
        ("Pega la ruta de un archivo de audio para reproducirlo.\n", "text"),
        ("⌨ ", "accent"),
        ("Tab", "brand"), (" autocompleta  ·  ", "muted"),
        ("Ctrl+C", "brand"), (" cancela  ·  ", "muted"),
        ("Ctrl+D", "brand"), (" sale", "muted"),
    )
