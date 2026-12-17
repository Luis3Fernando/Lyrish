"""Nombre de una opción de una lista, marcado si es la activa."""
from rich.text import Text

CURRENT_MARKER = "▶"
OTHER_MARKER = " "


def marked_name(name: str, is_current: bool) -> Text:
    marker = CURRENT_MARKER if is_current else OTHER_MARKER
    return Text(f"{marker} {name}", style="brand" if is_current else "text")
