"""Comandos disponibles en la terminal de Lyrish.

Para agregar un comando: escribe su función `_cmd_xxx(session, args)` y
regístralo en COMMANDS. La ayuda y el autocompletado se generan solos.
"""
import difflib
import os
from dataclasses import dataclass, field
from typing import Callable

from lyrish.cli import ui
from lyrish.cli.themes import THEMES
from lyrish.playback.formats import SUPPORTED_EXTENSIONS, is_supported_audio


@dataclass
class Command:
    name: str
    description: str
    handler: Callable
    aliases: list = field(default_factory=list)
    usage: str = ""


# --- Handlers -------------------------------------------------------------

def _cmd_help(session, args):
    ui.show_help(COMMANDS)


def _cmd_menu(session, args):
    ui.info("Aún no hay canciones en el historial.")


def _cmd_theme(session, args):
    if not args:
        ui.show_themes()
        return

    name = args.strip().lower()
    if name not in THEMES:
        ui.error(f"No existe el tema '{name}'. Disponibles: {', '.join(THEMES)}")
        return

    ui.set_theme(name)
    ui.show_welcome()
    ui.success(f"Tema '{name}' activado.")


def _cmd_clear(session, args):
    ui.show_welcome()


def _cmd_exit(session, args):
    session.running = False


COMMANDS = [
    Command("/ayuda", "Muestra esta lista de comandos", _cmd_help, ["/help", "/?"]),
    Command("/menu", "Canciones que ya reprodujiste", _cmd_menu, ["/historial"]),
    Command("/tema", "Lista los temas o cambia al indicado", _cmd_theme, usage="[nombre]"),
    Command("/limpiar", "Limpia la pantalla", _cmd_clear, ["/cls"]),
    Command("/salir", "Cierra Lyrish", _cmd_exit, ["/exit", "/q"]),
]

_LOOKUP = {alias: cmd for cmd in COMMANDS for alias in [cmd.name, *cmd.aliases]}


# --- Despacho -------------------------------------------------------------

def handle_input(session, text):
    """Decide qué hacer con lo que escribió el usuario."""
    text = text.strip()
    if not text:
        return

    if text.startswith("/"):
        _run_command(session, text)
    else:
        _handle_path(session, text)


def _run_command(session, text):
    name, _, args = text.partition(" ")
    command = _LOOKUP.get(name.lower())

    if command is None:
        suggestion = difflib.get_close_matches(name.lower(), _LOOKUP.keys(), n=1)
        hint = f" ¿Quisiste decir {suggestion[0]}?" if suggestion else " Escribe /ayuda para ver los comandos."
        ui.error(f"Comando desconocido: {name}.{hint}")
        return

    command.handler(session, args)


def _handle_path(session, text):
    # "Copiar como ruta" en Windows agrega comillas.
    path = os.path.expanduser(text.strip().strip('"').strip("'"))

    if not os.path.isfile(path):
        ui.error(f"No encontré el archivo: {path}")
        return

    if not is_supported_audio(path):
        ui.warning(f"Formato no soportado. Usa: {', '.join(SUPPORTED_EXTENSIONS)}")
        return

    ui.show_song_detected(os.path.abspath(path))
