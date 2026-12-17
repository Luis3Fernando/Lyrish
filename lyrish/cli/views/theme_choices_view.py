"""Opciones del selector de temas: el nombre y la muestra en los colores de cada tema, y su descripción."""
from typing import Sequence

from lyrish.cli.languages.models import Language
from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import COLUMN_GAP, ChoiceLabel

SWATCH_BLOCK = "██"


def theme_choices(themes: Sequence[ColorTheme], language: Language, palette: ColorTheme) -> list[ChoiceLabel]:
    name_width = max(len(theme.name) for theme in themes)
    return [_theme_label(theme, name_width, language, palette) for theme in themes]


def _theme_label(theme: ColorTheme, name_width: int, language: Language, palette: ColorTheme) -> ChoiceLabel:
    name = ((f"bold {theme.brand}", theme.name.ljust(name_width)), ("", COLUMN_GAP))
    swatch = tuple((color, SWATCH_BLOCK) for color in theme.gradient)
    description = (("", COLUMN_GAP), (palette.muted, language.pick(theme.description)))
    return name + swatch + description
