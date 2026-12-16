"""Contratos del módulo de configuración."""
from typing import Protocol

from lyrish.modules.settings.models import Settings


class SettingsStore(Protocol):
    def load(self) -> Settings: ...

    def save(self, settings: Settings) -> None: ...
