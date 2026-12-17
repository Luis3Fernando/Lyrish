"""Tests del catálogo de temas."""
from lyrish.cli.themes.catalog import DEFAULT_THEME, THEMES, theme_or_default
from lyrish.cli.views.banner_view import BANNER_HEIGHT


def test_theme_names_are_unique() -> None:
    names = [theme.name for theme in THEMES]
    assert len(names) == len(set(names))


def test_every_theme_colors_each_banner_row() -> None:
    assert all(len(theme.gradient) == BANNER_HEIGHT for theme in THEMES)


def test_saved_theme_is_used() -> None:
    assert theme_or_default("matrix").name == "matrix"


def test_missing_or_unknown_theme_falls_back_to_default() -> None:
    assert theme_or_default(None) == DEFAULT_THEME
    assert theme_or_default("borrado") == DEFAULT_THEME
