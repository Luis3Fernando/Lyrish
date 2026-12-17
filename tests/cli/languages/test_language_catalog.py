"""Tests del catálogo de idiomas."""
from lyrish.cli.languages.catalog import DEFAULT_LANGUAGE, LANGUAGES, find_language, language_or_default
from lyrish.cli.languages.english import ENGLISH
from lyrish.cli.themes.catalog import THEMES


def test_finds_by_code_or_name() -> None:
    assert find_language("EN") == ENGLISH
    assert find_language("english") == ENGLISH


def test_saved_language_is_used() -> None:
    assert language_or_default("en") == ENGLISH


def test_missing_or_unknown_language_falls_back_to_default() -> None:
    assert language_or_default(None) == DEFAULT_LANGUAGE
    assert language_or_default("klingon") == DEFAULT_LANGUAGE


def test_language_codes_are_unique() -> None:
    codes = [language.code for language in LANGUAGES]
    assert len(codes) == len(set(codes))


def test_every_theme_is_described_in_every_language() -> None:
    assert all(language.pick(theme.description) for theme in THEMES for language in LANGUAGES)
