"""Modelos del módulo del visualizador."""
from dataclasses import dataclass


@dataclass(frozen=True)
class LoudnessProfile:
    frame_seconds: float
    rms_by_frame: tuple[float, ...]
