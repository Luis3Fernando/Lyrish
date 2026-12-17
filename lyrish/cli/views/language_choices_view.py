"""Opciones del selector de idiomas: su código y su nombre."""
from typing import Sequence

from lyrish.cli.languages.models import Language
from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import COLUMN_GAP, ChoiceLabel


def language_choices(languages: Sequence[Language], palette: ColorTheme) -> list[ChoiceLabel]:
    return [
        ((palette.text, language.code), ("", COLUMN_GAP), (palette.muted, language.name))
        for language in languages
    ]
