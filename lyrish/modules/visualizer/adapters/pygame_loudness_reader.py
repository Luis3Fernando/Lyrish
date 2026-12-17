"""Mide la energía de cada trocito de una canción cargándola entera con pygame y numpy."""
from pathlib import Path

import numpy
import pygame

from lyrish.modules.visualizer.models import LoudnessProfile

FRAME_SECONDS = 0.05
CHANNEL_AXIS = 1
SAMPLES_IN_FRAME_AXIS = 1
FULL_SCALE_FLOAT = 1.0


class PygameLoudnessReader:
    def __init__(self) -> None:
        pygame.mixer.init()

    def read(self, path: Path) -> LoudnessProfile | None:
        try:
            samples = pygame.sndarray.array(pygame.mixer.Sound(str(path)))
        except (pygame.error, OSError, MemoryError):
            return None
        frequency, _, _ = pygame.mixer.get_init()
        return LoudnessProfile(FRAME_SECONDS, _rms_by_frame(samples, round(frequency * FRAME_SECONDS)))


def _rms_by_frame(samples: numpy.ndarray, frame_length: int) -> tuple[float, ...]:
    mono = _as_mono(samples) / _full_scale(samples.dtype)
    frame_count = len(mono) // frame_length
    frames = mono[: frame_count * frame_length].reshape(frame_count, frame_length)
    return tuple(numpy.sqrt(numpy.mean(numpy.square(frames), axis=SAMPLES_IN_FRAME_AXIS)).tolist())


def _as_mono(samples: numpy.ndarray) -> numpy.ndarray:
    if samples.ndim == 1:
        return samples.astype(numpy.float32)
    return samples.mean(axis=CHANNEL_AXIS, dtype=numpy.float32)


def _full_scale(sample_type: numpy.dtype) -> float:
    if numpy.issubdtype(sample_type, numpy.integer):
        return float(numpy.iinfo(sample_type).max)
    return FULL_SCALE_FLOAT
