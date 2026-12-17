"""Modelo de un idioma: su código, su nombre y todos los textos de la interfaz."""
from dataclasses import dataclass
from typing import Mapping

LocalizedText = Mapping[str, str]


@dataclass(frozen=True)
class CommandText:
    name: str
    description: str
    aliases: tuple[str, ...] = ()
    usage: str = ""

    @property
    def names(self) -> tuple[str, ...]:
        return (self.name, *self.aliases)

    @property
    def signature(self) -> str:
        return f"{self.name} {self.usage}" if self.usage else self.name


@dataclass(frozen=True)
class Texts:
    help_command: CommandText
    menu_command: CommandText
    folder_command: CommandText
    remove_folder_command: CommandText
    theme_command: CommandText
    language_command: CommandText
    clear_command: CommandText
    exit_command: CommandText
    banner_subtitle: str
    welcome_hint: str
    farewell: str
    cancelled: str
    unknown_command: str
    did_you_mean: str
    see_commands: str
    choose_number: str
    file_not_found: str
    unsupported_format: str
    searching_lyrics: str
    song_finished: str
    playback_failed: str
    song_stopped: str
    no_lyrics: str
    stops_song: str
    help_title: str
    command_header: str
    aliases_header: str
    description_header: str
    paste_tip: str
    tab_tip: str
    cancel_tip: str
    exit_tip: str
    folder_not_found: str
    folder_saved: str
    no_folders_yet: str
    folders_title: str
    remove_folder_hint: str
    no_saved_folders: str
    folder_to_remove_question: str
    folder_removed: str
    song_question: str
    no_song_matches: str
    empty_library: str
    library_title: str
    more_songs_hint: str
    themes_title: str
    change_theme_hint: str
    unknown_theme: str
    theme_activated: str
    languages_title: str
    change_language_hint: str
    unknown_language: str
    language_activated: str


@dataclass(frozen=True)
class Language:
    code: str
    name: str
    texts: Texts

    def pick(self, text: LocalizedText) -> str:
        return text[self.code]
