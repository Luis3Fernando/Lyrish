"""Guarda la configuración en un documento JSON, ignorando valores con tipos inesperados."""
from dataclasses import asdict

from lyrish.modules.settings.models import Settings
from lyrish.modules.storage.interfaces import JsonDocument


class DocumentSettingsStore:
    def __init__(self, document: JsonDocument) -> None:
        self._document = document

    def load(self) -> Settings:
        data = self._document.read()
        if not isinstance(data, dict):
            return Settings()
        return Settings(theme=_text_or_none(data.get("theme")), language=_text_or_none(data.get("language")))

    def save(self, settings: Settings) -> None:
        self._document.write(asdict(settings))


def _text_or_none(value: object) -> str | None:
    return value if isinstance(value, str) else None
