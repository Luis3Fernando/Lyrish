"""Tests del documento JSON guardado en un archivo."""
from pathlib import Path

from lyrish.modules.storage.adapters.json_file import JsonFile

DATA = {"carpetas": ["C:/Música"], "tema": "retro"}


def test_written_data_is_read_back(tmp_path: Path) -> None:
    file = tmp_path / "datos" / "documento.json"
    JsonFile(file).write(DATA)
    assert JsonFile(file).read() == DATA


def test_keeps_accents_readable(tmp_path: Path) -> None:
    file = tmp_path / "documento.json"
    JsonFile(file).write(DATA)
    assert "Música" in file.read_text(encoding="utf-8")


def test_missing_file_reads_as_nothing(tmp_path: Path) -> None:
    assert JsonFile(tmp_path / "documento.json").read() is None


def test_corrupt_file_reads_as_nothing(tmp_path: Path) -> None:
    file = tmp_path / "documento.json"
    file.write_text("{ esto no es json", encoding="utf-8")
    assert JsonFile(file).read() is None


def test_failed_write_does_not_raise(tmp_path: Path) -> None:
    blocking_file = tmp_path / "ocupado"
    blocking_file.write_text("")
    JsonFile(blocking_file / "documento.json").write(DATA)
