"""Todo lo que se dibuja en la terminal."""
import os

from rich.console import Console, Group
from rich.markup import escape
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from lyrish.cli.themes import DEFAULT_THEME, THEMES, get_theme, rich_theme

console = Console()
# El tema se apila sobre el base para poder reemplazarlo luego con set_theme.
console.push_theme(rich_theme(DEFAULT_THEME))
_current_theme = DEFAULT_THEME

# Letras del banner (fuente "ANSI Shadow"), una lista de filas por letra.
_LETTERS = {
    "L": ["██╗     ", "██║     ", "██║     ", "██║     ", "███████╗", "╚══════╝"],
    "Y": ["██╗   ██╗", "╚██╗ ██╔╝", " ╚████╔╝ ", "  ╚██╔╝  ", "   ██║   ", "   ╚═╝   "],
    "R": ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔══██╗", "██║  ██║", "╚═╝  ╚═╝"],
    "I": ["██╗", "██║", "██║", "██║", "██║", "╚═╝"],
    "S": ["███████╗", "██╔════╝", "███████╗", "╚════██║", "███████║", "╚══════╝"],
    "H": ["██╗  ██╗", "██║  ██║", "███████║", "██╔══██║", "██║  ██║", "╚═╝  ╚═╝"],
}
_BANNER_ROWS = ["".join(_LETTERS[c][row] for c in "LYRISH") for row in range(6)]
_BANNER_WIDTH = max(len(r) for r in _BANNER_ROWS)


# --- Tema -----------------------------------------------------------------

def current_theme():
    return _current_theme


def set_theme(name):
    """Cambia el tema activo de toda la UI."""
    global _current_theme
    console.pop_theme()
    console.push_theme(rich_theme(name))
    _current_theme = name


# --- Pantallas ------------------------------------------------------------

def show_banner():
    gradient = get_theme(_current_theme)["gradient"]

    if console.width >= _BANNER_WIDTH + 4:
        title = Text()
        for row, color in zip(_BANNER_ROWS, gradient):
            title.append(row + "\n", style=f"bold {color}")
        title.rstrip()
    else:
        # Ventana angosta: banner compacto.
        title = Text("♪ L Y R I S H ♪", style=f"bold {gradient[0]}")

    subtitle = Text("Tu música, con la letra en tiempo real", style="muted")
    console.print(Panel(Group(title, Text(), subtitle), border_style="border", expand=False, padding=(1, 2)))


def show_welcome():
    console.clear()
    show_banner()
    console.print(
        "  [muted]Pega la ruta de una canción o escribe[/muted] [accent]/ayuda[/accent]"
        "[muted] para ver los comandos.[/muted]\n"
    )


def show_help(commands):
    table = Table(box=None, show_header=True, header_style="accent", padding=(0, 2))
    table.add_column("Comando", style="brand", no_wrap=True)
    table.add_column("Alias", style="muted")
    table.add_column("Descripción", style="text")

    for cmd in commands:
        usage = cmd.name + (f" {cmd.usage}" if cmd.usage else "")
        table.add_row(usage, ", ".join(cmd.aliases), cmd.description)

    tips = Text.assemble(
        ("\n♪ ", "accent"),
        ("Pega la ruta de un archivo de audio para reproducirlo.\n", "text"),
        ("⌨ ", "accent"),
        ("Tab", "brand"), (" autocompleta  ·  ", "muted"),
        ("Ctrl+C", "brand"), (" cancela  ·  ", "muted"),
        ("Ctrl+D", "brand"), (" sale", "muted"),
    )
    console.print(Panel(Group(table, tips), title="[brand]Comandos[/brand]", border_style="border",
                        expand=False, padding=(1, 2)))


def show_themes():
    table = Table(box=None, show_header=False, padding=(0, 2))
    table.add_column(no_wrap=True)
    table.add_column(no_wrap=True)
    table.add_column()

    for name, theme in THEMES.items():
        marker = "▶" if name == _current_theme else " "
        swatch = Text()
        for color in theme["gradient"]:
            swatch.append("██", style=color)
        table.add_row(Text(f"{marker} {name}", style="brand" if marker == "▶" else "text"),
                      swatch, Text(theme["description"], style="muted"))

    console.print(Panel(table, title="[brand]Temas[/brand]", border_style="border", expand=False,
                        padding=(1, 2)))
    console.print("  [muted]Usa[/muted] [accent]/tema <nombre>[/accent] [muted]para cambiarlo.[/muted]")


def show_song_detected(path):
    folder, filename = os.path.split(path)
    name, ext = os.path.splitext(filename)

    body = Table(box=None, show_header=False, padding=(0, 1))
    body.add_column(style="muted", no_wrap=True)
    body.add_column(style="text")
    body.add_row("Canción", Text(name, style="accent"))
    body.add_row("Formato", Text(ext.lstrip(".").upper()))
    body.add_row("Carpeta", Text(folder or "."))

    console.print(Panel(body, title="[brand]♪ Canción detectada[/brand]", border_style="border",
                        expand=False, padding=(1, 2)))
    console.print("  [muted]La reproducción con letra llega en el siguiente paso.[/muted]")


# --- Mensajes cortos ------------------------------------------------------

def info(message):
    console.print(f"  [accent]›[/accent] [text]{escape(message)}[/text]")


def success(message):
    console.print(f"  [ok]✔[/ok] [text]{escape(message)}[/text]")


def warning(message):
    console.print(f"  [warn]![/warn] [text]{escape(message)}[/text]")


def error(message):
    console.print(f"  [err]✖[/err] [text]{escape(message)}[/text]")
