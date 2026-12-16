"""Guarda la biblioteca en un archivo JSON dentro de la carpeta de datos del usuario."""
import json
from dataclasses import fields
from pathlib import Path

from lyrish.modules.library.models import LibraryState

FILE_ENCODING = "utf-8"
JSON_INDENT = 2


class JsonLibraryStore:
    def __init__(self, file: Path) -> None:
        self._file = file

    def load(self) -> LibraryState:
        try:
            data = json.loads(self._file.read_text(encoding=FILE_ENCODING))
        except (OSError, ValueError):
            return LibraryState()
        if not isinstance(data, dict):
            return LibraryState()
        return LibraryState(**{field.name: _paths(data.get(field.name)) for field in fields(LibraryState)})

    def save(self, state: LibraryState) -> None:
        data = {field.name: [str(path) for path in getattr(state, field.name)] for field in fields(LibraryState)}
        try:
            self._file.parent.mkdir(parents=True, exist_ok=True)
            self._file.write_text(json.dumps(data, ensure_ascii=False, indent=JSON_INDENT), encoding=FILE_ENCODING)
        except OSError:
            return


def _paths(value: object) -> tuple[Path, ...]:
    if not isinstance(value, list):
        return ()
    return tuple(Path(item) for item in value if isinstance(item, str))
