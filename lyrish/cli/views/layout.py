"""Piezas visuales compartidas por todas las vistas."""
from rich.console import RenderableType
from rich.panel import Panel
from rich.text import Text

INDENT = "  "
PANEL_VERTICAL_PADDING = 1
PANEL_HORIZONTAL_PADDING = 2
PANEL_BORDER_WIDTH = 1
PANEL_FRAME_WIDTH = 2 * (PANEL_HORIZONTAL_PADDING + PANEL_BORDER_WIDTH)
TABLE_PADDING = (0, 2)
COMMAND_SLOT = "\x00"

COLUMN_GAP = "  "

ChoiceLabel = tuple[tuple[str, str], ...]


def framed_panel(content: RenderableType, title: str | None = None, expand: bool = False) -> Panel:
    return Panel(
        content,
        title=Text(title, style="brand") if title else None,
        border_style="border",
        expand=expand,
        padding=(PANEL_VERTICAL_PADDING, PANEL_HORIZONTAL_PADDING),
    )


def command_hint(template: str, command: str, **values: object) -> Text:
    before, _, after = template.format(command=COMMAND_SLOT, **values).partition(COMMAND_SLOT)
    return Text.assemble(INDENT, (before, "muted"), (command, "accent"), (after, "muted"))
