"""Modelo de un tema de color y su conversión a estilos de rich."""
from dataclasses import dataclass

from rich.theme import Theme

from lyrish.cli.languages.models import LocalizedText


@dataclass(frozen=True)
class ColorTheme:
    name: str
    description: LocalizedText
    gradient: tuple[str, ...]
    brand: str
    accent: str
    text: str
    muted: str
    success: str
    warning: str
    error: str
    border: str

    def to_rich_theme(self) -> Theme:
        return Theme(
            {
                "brand": _bold(self.brand),
                "accent": _bold(self.accent),
                "text": self.text,
                "muted": self.muted,
                "success": _bold(self.success),
                "warning": _bold(self.warning),
                "error": _bold(self.error),
                "border": self.border,
            }
        )


def _bold(color: str) -> str:
    return f"bold {color}"
