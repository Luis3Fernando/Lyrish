"""Catálogo de temas: agregar un tema es agregar una entrada aquí."""
from lyrish.cli.themes.models import ColorTheme

THEMES: tuple[ColorTheme, ...] = (
    ColorTheme(
        name="neon",
        description="Fiesta: magenta y cian eléctricos",
        gradient=("#ff00ff", "#d400ff", "#a100ff", "#6e3bff", "#00b3ff", "#00ffff"),
        brand="#ff00ff",
        accent="#00ffff",
        text="#f2e9ff",
        muted="#8a7aa8",
        success="#39ff14",
        warning="#ffe600",
        error="#ff2a6d",
        border="#ff00ff",
    ),
    ColorTheme(
        name="minimal",
        description="Blanco y gris, sin distracciones",
        gradient=("#ffffff", "#e6e6e6", "#cccccc", "#b3b3b3", "#999999", "#808080"),
        brand="#ffffff",
        accent="#d0d0d0",
        text="#e6e6e6",
        muted="#7a7a7a",
        success="#a8e6a1",
        warning="#e6d690",
        error="#e69a9a",
        border="#5c5c5c",
    ),
    ColorTheme(
        name="retro",
        description="Monitor ámbar de los 80",
        gradient=("#ffd37a", "#ffc24d", "#ffb000", "#e69a00", "#cc8400", "#b36f00"),
        brand="#ffb000",
        accent="#ffd37a",
        text="#ffcc66",
        muted="#9a6a1a",
        success="#ffd37a",
        warning="#ff8c00",
        error="#ff5a36",
        border="#cc8400",
    ),
    ColorTheme(
        name="matrix",
        description="Verde fósforo sobre negro",
        gradient=("#c8ffc8", "#8cff8c", "#50ff50", "#1aff1a", "#00cc00", "#009900"),
        brand="#00ff41",
        accent="#a8ffb0",
        text="#c8ffc8",
        muted="#2f7a3a",
        success="#00ff41",
        warning="#d4ff00",
        error="#ff3b3b",
        border="#00cc33",
    ),
)

DEFAULT_THEME = THEMES[0]


def find_theme(name: str) -> ColorTheme | None:
    return next((theme for theme in THEMES if theme.name == name.lower()), None)


def theme_or_default(name: str | None) -> ColorTheme:
    return (find_theme(name) if name else None) or DEFAULT_THEME
