"""Piezas visuales compartidas por todas las vistas."""
from rich.console import RenderableType
from rich.panel import Panel

INDENT = "  "
PANEL_VERTICAL_PADDING = 1
PANEL_HORIZONTAL_PADDING = 2
PANEL_BORDER_WIDTH = 1
PANEL_FRAME_WIDTH = 2 * (PANEL_HORIZONTAL_PADDING + PANEL_BORDER_WIDTH)
TABLE_PADDING = (0, 2)
COMPACT_TABLE_PADDING = (0, 1)


def framed_panel(content: RenderableType, title: str | None = None) -> Panel:
    return Panel(
        content,
        title=f"[brand]{title}[/brand]" if title else None,
        border_style="border",
        expand=False,
        padding=(PANEL_VERTICAL_PADDING, PANEL_HORIZONTAL_PADDING),
    )
