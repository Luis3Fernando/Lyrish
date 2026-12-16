"""Tests del catálogo de temas."""
from lyrish.cli.themes.catalog import DEFAULT_THEME, theme_or_default


def test_saved_theme_is_used() -> None:
    assert theme_or_default("matrix").name == "matrix"


def test_missing_or_unknown_theme_falls_back_to_default() -> None:
    assert theme_or_default(None) == DEFAULT_THEME
    assert theme_or_default("borrado") == DEFAULT_THEME
