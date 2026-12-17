"""Lo que se ve cuando suena música sin letra: un ecualizador que sigue el volumen o tres puntos de cuenta regresiva."""
from math import floor, sin

from rich.text import Text

from lyrish.modules.lyrics.models import LyricGap

BAR_COUNT = 12
BAR_LEVELS = "▁▂▃▄▅▆▇█"
BAR_SEPARATOR = " "
BAR_STYLES = ("brand", "accent")
BASE_SPEED = 3.0
SPEED_STEP = 0.9
SPEED_VARIETY = 5
SPEED_SHUFFLE = 7
PHASE_STEP = 1.7
SLOW_WAVE_RATIO = 0.37
FAST_WAVE_WEIGHT = 0.6
SLOW_WAVE_WEIGHT = 0.4
STEADY_SHARE_OF_LEVEL = 0.5
DOT_COUNT = 3
DOT_FILLED = "●"
DOT_EMPTY = "○"
DOT_SEPARATOR = "  "
CENTER = "center"


def render_interlude(gap: LyricGap, elapsed_seconds: float, level: float | None) -> Text:
    if gap.countdown is None:
        return render_equalizer(elapsed_seconds, level)
    return render_countdown(gap.countdown)


def render_equalizer(elapsed_seconds: float, level: float | None) -> Text:
    equalizer = Text(justify=CENTER)
    for index in range(BAR_COUNT):
        if index:
            equalizer.append(BAR_SEPARATOR)
        equalizer.append(_bar(index, elapsed_seconds, level), style=BAR_STYLES[index % len(BAR_STYLES)])
    return equalizer


def render_countdown(countdown: float) -> Text:
    filled = min(DOT_COUNT, floor(countdown * DOT_COUNT) + 1)
    dots = [DOT_FILLED] * filled + [DOT_EMPTY] * (DOT_COUNT - filled)
    return Text(DOT_SEPARATOR.join(dots), style="accent", justify=CENTER)


def _bar(index: int, elapsed_seconds: float, level: float | None) -> str:
    speed = BASE_SPEED + (index * SPEED_SHUFFLE % SPEED_VARIETY) * SPEED_STEP
    phase = index * PHASE_STEP
    fast_wave = sin(elapsed_seconds * speed + phase)
    slow_wave = sin(elapsed_seconds * speed * SLOW_WAVE_RATIO + 2 * phase)
    wave_height = (FAST_WAVE_WEIGHT * fast_wave + SLOW_WAVE_WEIGHT * slow_wave + 1) / 2
    height = wave_height if level is None else _follow_level(wave_height, level)
    return BAR_LEVELS[min(floor(height * len(BAR_LEVELS)), len(BAR_LEVELS) - 1)]


def _follow_level(wave_height: float, level: float) -> float:
    return level * (STEADY_SHARE_OF_LEVEL + (1 - STEADY_SHARE_OF_LEVEL) * wave_height)
