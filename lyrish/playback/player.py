"""Reproductor de audio basado en pygame.mixer."""
import pygame


class PygamePlayer:
    def __init__(self):
        pygame.mixer.init()

    def play(self, path):
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()

    def stop(self):
        pygame.mixer.music.stop()

    def pause(self):
        pygame.mixer.music.pause()

    def is_playing(self):
        return pygame.mixer.music.get_busy()

    def position(self):
        """Segundos transcurridos desde que empezó la canción."""
        return pygame.mixer.music.get_pos() / 1000.0
