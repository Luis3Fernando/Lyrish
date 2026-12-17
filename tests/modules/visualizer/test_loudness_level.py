"""Tests del nivel de volumen en cada momento de la canción."""
from pytest import approx

from lyrish.modules.visualizer.loudness_level import level_at
from lyrish.modules.visualizer.models import LoudnessProfile

HALF_SECOND = 0.5
LOUD = 0.8
QUIET = 0.05
WHISPER = 0.001
PROFILE = LoudnessProfile(HALF_SECOND, (LOUD, QUIET, 0.0, WHISPER))


def test_loud_part_fills_the_level() -> None:
    assert level_at(PROFILE, 0.2) == approx(1.0)


def test_quiet_part_has_a_middle_level() -> None:
    assert 0.2 < level_at(PROFILE, 0.7) < 0.6


def test_silence_has_no_level() -> None:
    assert level_at(PROFILE, 1.2) == 0.0


def test_whisper_below_the_floor_counts_as_silence() -> None:
    assert level_at(PROFILE, 1.7) == 0.0


def test_after_the_end_there_is_no_level() -> None:
    assert level_at(PROFILE, 9.0) == 0.0
