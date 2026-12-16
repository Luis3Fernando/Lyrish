"""Contratos del módulo de almacenamiento."""
from typing import Protocol


class JsonDocument(Protocol):
    def read(self) -> object | None: ...

    def write(self, data: object) -> None: ...
