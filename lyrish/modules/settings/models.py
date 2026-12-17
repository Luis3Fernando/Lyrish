"""Modelos del módulo de configuración."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    theme: str | None = None
    language: str | None = None
