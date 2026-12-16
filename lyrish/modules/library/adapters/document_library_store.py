"""Guarda la biblioteca en un documento JSON: una lista de rutas por cada campo del estado."""
from dataclasses import fields
from pathlib import Path

from lyrish.modules.library.models import LibraryState
from lyrish.modules.storage.interfaces import JsonDocument


class DocumentLibraryStore:
    def __init__(self, document: JsonDocument) -> None:
        self._document = document

    def load(self) -> LibraryState:
        data = self._document.read()
        if not isinstance(data, dict):
            return LibraryState()
        return LibraryState(**{field.name: _paths(data.get(field.name)) for field in fields(LibraryState)})

    def save(self, state: LibraryState) -> None:
        self._document.write(
            {field.name: [str(path) for path in getattr(state, field.name)] for field in fields(LibraryState)}
        )


def _paths(value: object) -> tuple[Path, ...]:
    if not isinstance(value, list):
        return ()
    return tuple(Path(item) for item in value if isinstance(item, str))
