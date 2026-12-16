"""Nombre del archivo con que se guarda la letra de una canción en la biblioteca."""
import re

from lyrish.modules.lyrics.lrc_parser import LRC_EXTENSION
from lyrish.modules.songs.models import Song

ARTIST_TITLE_SEPARATOR = " - "
INVALID_FILE_NAME_CHARACTERS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
REPLACEMENT_CHARACTER = "_"
EDGE_CHARACTERS_TO_TRIM = " ."


def lyrics_file_name(song: Song) -> str:
    base_name = f"{song.artist}{ARTIST_TITLE_SEPARATOR}{song.name}" if song.artist else song.name
    safe_name = INVALID_FILE_NAME_CHARACTERS.sub(REPLACEMENT_CHARACTER, base_name).strip(EDGE_CHARACTERS_TO_TRIM)
    return f"{safe_name}{LRC_EXTENSION}"
