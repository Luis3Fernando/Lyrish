"""Convierte la energía del audio en un nivel de 0 a 1 y busca el que suena en cada momento."""
from math import floor, log10

from lyrish.modules.visualizer.models import LoudnessProfile

QUIETEST_DECIBELS = -40.0
LOUDEST_DECIBELS = -6.0
DECIBELS_PER_DECADE = 20.0
SILENT = 0.0
FULL = 1.0


def level_at(profile: LoudnessProfile, elapsed_seconds: float) -> float:
    index = floor(elapsed_seconds / profile.frame_seconds)
    if not 0 <= index < len(profile.rms_by_frame):
        return SILENT
    return _level_from_rms(profile.rms_by_frame[index])


def _level_from_rms(rms: float) -> float:
    if rms <= 0:
        return SILENT
    decibels = DECIBELS_PER_DECADE * log10(rms)
    level = (decibels - QUIETEST_DECIBELS) / (LOUDEST_DECIBELS - QUIETEST_DECIBELS)
    return min(max(level, SILENT), FULL)
