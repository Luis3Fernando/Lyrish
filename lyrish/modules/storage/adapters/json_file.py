"""Documento JSON en un archivo del disco: si falta o está dañado se lee como vacío."""
import json
from pathlib import Path

FILE_ENCODING = "utf-8"
JSON_INDENT = 2


class JsonFile:
    def __init__(self, path: Path) -> None:
        self._path = path

    def read(self) -> object | None:
        try:
            return json.loads(self._path.read_text(encoding=FILE_ENCODING))
        except (OSError, ValueError):
            return None

    def write(self, data: object) -> None:
        try:
            self._path.parent.mkdir(parents=True, exist_ok=True)
            self._path.write_text(json.dumps(data, ensure_ascii=False, indent=JSON_INDENT), encoding=FILE_ENCODING)
        except OSError:
            return
