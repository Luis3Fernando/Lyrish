"""Lo que se ve cuando suena música sin letra: un ecualizador animado o tres puntos de cuenta regresiva."""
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
DOT_COUNT = 3
DOT_FILLED = "●"
DOT_EMPTY = "○"
DOT_SEPARATOR = "  "
CENTER = "center"


def render_interlude(gap: LyricGap, elapsed_seconds: float) -> Text:
    if gap.countdown is None:
        return render_equalizer(elapsed_seconds)
    return render_countdown(gap.countdown)


def render_equalizer(elapsed_seconds: float) -> Text:
    equalizer = Text(justify=CENTER)
    for index in range(BAR_COUNT):
        if index:
            equalizer.append(BAR_SEPARATOR)
        equalizer.append(_bar(index, elapsed_seconds), style=BAR_STYLES[index % len(BAR_STYLES)])
    return equalizer


def render_countdown(countdown: float) -> Text:
    filled = min(DOT_COUNT, floor(countdown * DOT_COUNT) + 1)
    dots = [DOT_FILLED] * filled + [DOT_EMPTY] * (DOT_COUNT - filled)
    return Text(DOT_SEPARATOR.join(dots), style="accent", justify=CENTER)


def _bar(index: int, elapsed_seconds: float) -> str:
    speed = BASE_SPEED + (index * SPEED_SHUFFLE % SPEED_VARIETY) * SPEED_STEP
    phase = index * PHASE_STEP
    fast_wave = sin(elapsed_seconds * speed + phase)
    slow_wave = sin(elapsed_seconds * speed * SLOW_WAVE_RATIO + 2 * phase)
    height = (FAST_WAVE_WEIGHT * fast_wave + SLOW_WAVE_WEIGHT * slow_wave + 1) / 2
    return BAR_LEVELS[min(floor(height * len(BAR_LEVELS)), len(BAR_LEVELS) - 1)]
