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
        theme = data.get("theme")
        return Settings(theme=theme if isinstance(theme, str) else None)

    def save(self, settings: Settings) -> None:
        self._document.write(asdict(settings))
