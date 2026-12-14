"""Temas de color de Lyrish.

Cada tema define estilos semánticos (los que usa la UI por nombre) más el
degradado del banner y el color del prompt.
"""
from rich.theme import Theme

DEFAULT_THEME = "neon"

THEMES = {
    "neon": {
        "description": "Fiesta: magenta y cian eléctricos",
        "gradient": ["#ff00ff", "#d400ff", "#a100ff", "#6e3bff", "#00b3ff", "#00ffff"],
        "prompt": "#ff00ff",
        "styles": {
            "brand": "bold #ff00ff",
            "accent": "bold #00ffff",
            "text": "#f2e9ff",
            "muted": "#8a7aa8",
            "ok": "bold #39ff14",
            "warn": "bold #ffe600",
            "err": "bold #ff2a6d",
            "border": "#ff00ff",
        },
    },
    "minimal": {
        "description": "Blanco y gris, sin distracciones",
        "gradient": ["#ffffff", "#e6e6e6", "#cccccc", "#b3b3b3", "#999999", "#808080"],
        "prompt": "#ffffff",
        "styles": {
            "brand": "bold #ffffff",
            "accent": "bold #d0d0d0",
            "text": "#e6e6e6",
            "muted": "#7a7a7a",
            "ok": "bold #a8e6a1",
            "warn": "bold #e6d690",
            "err": "bold #e69a9a",
            "border": "#5c5c5c",
        },
    },
    "retro": {
        "description": "Monitor ámbar de los 80",
        "gradient": ["#ffd37a", "#ffc24d", "#ffb000", "#e69a00", "#cc8400", "#b36f00"],
        "prompt": "#ffb000",
        "styles": {
            "brand": "bold #ffb000",
            "accent": "bold #ffd37a",
            "text": "#ffcc66",
            "muted": "#9a6a1a",
            "ok": "bold #ffd37a",
            "warn": "bold #ff8c00",
            "err": "bold #ff5a36",
            "border": "#cc8400",
        },
    },
    "matrix": {
        "description": "Verde fósforo sobre negro",
        "gradient": ["#c8ffc8", "#8cff8c", "#50ff50", "#1aff1a", "#00cc00", "#009900"],
        "prompt": "#00ff41",
        "styles": {
            "brand": "bold #00ff41",
            "accent": "bold #a8ffb0",
            "text": "#c8ffc8",
            "muted": "#2f7a3a",
            "ok": "bold #00ff41",
            "warn": "bold #d4ff00",
            "err": "bold #ff3b3b",
            "border": "#00cc33",
        },
    },
}


def get_theme(name):
    return THEMES[name]


def rich_theme(name):
    return Theme(THEMES[name]["styles"])
