"""Catálogo de idiomas: agregar un idioma es agregar una entrada aquí."""
from lyrish.cli.languages.english import ENGLISH
from lyrish.cli.languages.models import Language
from lyrish.cli.languages.spanish import SPANISH

LANGUAGES: tuple[Language, ...] = (SPANISH, ENGLISH)

DEFAULT_LANGUAGE = LANGUAGES[0]


def find_language(name: str) -> Language | None:
    wanted = name.lower()
    return next(
        (language for language in LANGUAGES if wanted in (language.code, language.name.lower())),
        None,
    )


def language_or_default(code: str | None) -> Language:
    return (find_language(code) if code else None) or DEFAULT_LANGUAGE
