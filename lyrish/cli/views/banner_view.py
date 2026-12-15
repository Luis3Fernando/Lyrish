"""Banner con el nombre de Lyrish en letras grandes, o compacto si la ventana es angosta."""
from rich.console import Group
from rich.panel import Panel
from rich.text import Text

from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import PANEL_FRAME_WIDTH, framed_panel

BANNER_WORD = "LYRISH"
COMPACT_TITLE = "♪ L Y R I S H ♪"
SUBTITLE = "Tu música, con la letra en tiempo real"

LETTERS = {
    "L": ("██╗     ", "██║     ", "██║     ", "██║     ", "███████╗", "╚══════╝"),
    "Y": ("██╗   ██╗", "╚██╗ ██╔╝", " ╚████╔╝ ", "  ╚██╔╝  ", "   ██║   ", "   ╚═╝   "),
    "R": ("██████╗ ", "██╔══██╗", "██████╔╝", "██╔══██╗", "██║  ██║", "╚═╝  ╚═╝"),
    "I": ("██╗", "██║", "██║", "██║", "██║", "╚═╝"),
    "S": ("███████╗", "██╔════╝", "███████╗", "╚════██║", "███████║", "╚══════╝"),
    "H": ("██╗  ██╗", "██║  ██║", "███████║", "██╔══██║", "██║  ██║", "╚═╝  ╚═╝"),
}
BANNER_HEIGHT = len(LETTERS[BANNER_WORD[0]])
BANNER_ROWS = tuple(
    "".join(LETTERS[letter][row] for letter in BANNER_WORD) for row in range(BANNER_HEIGHT)
)
BANNER_WIDTH = max(len(row) for row in BANNER_ROWS)


def render_banner(theme: ColorTheme, available_width: int) -> Panel:
    fits = available_width >= BANNER_WIDTH + PANEL_FRAME_WIDTH
    title = _large_title(theme) if fits else _compact_title(theme)
    return framed_panel(Group(title, Text(), Text(SUBTITLE, style="muted")))


def _large_title(theme: ColorTheme) -> Text:
    title = Text()
    for row, color in zip(BANNER_ROWS, theme.gradient):
        title.append(row + "\n", style=f"bold {color}")
    title.rstrip()
    return title


def _compact_title(theme: ColorTheme) -> Text:
    return Text(COMPACT_TITLE, style=f"bold {theme.gradient[0]}")
