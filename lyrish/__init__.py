"""Lyrish: reproductor de terminal con letras sincronizadas."""
import os

__version__ = "0.1.0"

PYGAME_WELCOME_MESSAGE_VARIABLE = "PYGAME_HIDE_SUPPORT_PROMPT"
os.environ.setdefault(PYGAME_WELCOME_MESSAGE_VARIABLE, "1")
