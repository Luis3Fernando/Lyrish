"""Opciones del selector de carpetas de música guardadas."""
from pathlib import Path
from typing import Sequence

from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import ChoiceLabel


def folder_choices(folders: Sequence[Path], palette: ColorTheme) -> list[ChoiceLabel]:
    return [((palette.text, str(folder)),) for folder in folders]
