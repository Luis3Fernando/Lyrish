"""Contratos del módulo del visualizador."""
from pathlib import Path
from typing import Protocol

from lyrish.modules.visualizer.models import LoudnessProfile


class LoudnessReader(Protocol):
    def read(self, path: Path) -> LoudnessProfile | None: ...
