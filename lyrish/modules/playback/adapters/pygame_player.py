"""Reproductor de audio basado en pygame.mixer."""
import os
from pathlib import Path

from lyrish.modules.playback.interfaces import PlaybackError
from lyrish.modules.playback.playback_clock import PlaybackClock

PYGAME_WELCOME_MESSAGE_VARIABLE = "PYGAME_HIDE_SUPPORT_PROMPT"
os.environ.setdefault(PYGAME_WELCOME_MESSAGE_VARIABLE, "1")

import pygame


class PygamePlayer:
    def __init__(self, clock: PlaybackClock) -> None:
        pygame.mixer.init()
        self._clock = clock

    def play(self, path: Path) -> None:
        try:
            pygame.mixer.music.load(str(path))
            pygame.mixer.music.play()
        except pygame.error as error:
            raise PlaybackError(str(error)) from error
        self._clock.start()

    def stop(self) -> None:
        pygame.mixer.music.stop()
        self._clock.reset()

    def pause(self) -> None:
        pygame.mixer.music.pause()
        self._clock.pause()

    def resume(self) -> None:
        pygame.mixer.music.unpause()
        self._clock.resume()

    def is_playing(self) -> bool:
        return pygame.mixer.music.get_busy()

    def elapsed_seconds(self) -> float:
        return self._clock.elapsed_seconds()
