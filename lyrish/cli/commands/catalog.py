"""Catálogo de comandos: agregar un comando es agregar una entrada aquí."""
from lyrish.cli.commands.clear_command import CLEAR_COMMAND
from lyrish.cli.commands.command import Command
from lyrish.cli.commands.exit_command import EXIT_COMMAND
from lyrish.cli.commands.folder_command import FOLDER_COMMAND
from lyrish.cli.commands.help_command import HELP_COMMAND
from lyrish.cli.commands.language_command import LANGUAGE_COMMAND
from lyrish.cli.commands.menu_command import MENU_COMMAND
from lyrish.cli.commands.remove_folder_command import REMOVE_FOLDER_COMMAND
from lyrish.cli.commands.theme_command import THEME_COMMAND

COMMANDS: tuple[Command, ...] = (
    HELP_COMMAND,
    MENU_COMMAND,
    FOLDER_COMMAND,
    REMOVE_FOLDER_COMMAND,
    THEME_COMMAND,
    LANGUAGE_COMMAND,
    CLEAR_COMMAND,
    EXIT_COMMAND,
)
