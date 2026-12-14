"""Punto de composición: crea las piezas de la app y las conecta.

Cuando existan el buscador de letras, el historial y el reproductor en
sesión, se construyen aquí y se inyectan en la sesión de la CLI.
"""
from lyrish.cli.session import Session
from lyrish.cli.shell import run


def main():
    run(Session())
