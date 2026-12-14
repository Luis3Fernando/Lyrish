"""Bucle interactivo: lee lo que escribe el usuario y lo despacha."""
from prompt_toolkit import PromptSession
from prompt_toolkit.formatted_text import FormattedText
from prompt_toolkit.history import InMemoryHistory

from lyrish.cli import ui
from lyrish.cli.commands import handle_input
from lyrish.cli.completer import LyrishCompleter
from lyrish.cli.themes import get_theme


def _prompt_message():
    color = get_theme(ui.current_theme())["prompt"]
    return FormattedText([(f"bold {color}", "lyrish"), ("", " "), (color, "❯ ")])


def run(session):
    prompt = PromptSession(history=InMemoryHistory(), completer=LyrishCompleter())

    ui.show_welcome()

    while session.running:
        try:
            text = prompt.prompt(_prompt_message)
        except KeyboardInterrupt:
            # Ctrl+C en el prompt solo limpia la línea.
            continue
        except EOFError:
            # Ctrl+D sale.
            break

        handle_input(session, text)

    ui.console.print("\n  [brand]♪[/brand] [muted]Gracias por usar Lyrish. ¡Hasta la próxima![/muted]\n")
