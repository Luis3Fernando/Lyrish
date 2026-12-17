"""Opciones del selector de canciones con su título y artista, marcando las que sonaron hace poco."""
from dataclasses import dataclass
from typing import Sequence

from rich.text import Text

from lyrish.cli.languages.models import Texts
from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import COLUMN_GAP, ChoiceLabel, command_hint
from lyrish.modules.songs.models import Song

RECENT_MARKER = "↺ "
NOT_RECENT_MARKER = "  "


@dataclass(frozen=True)
class MenuRow:
    song: Song
    is_recent: bool


def song_choices(rows: Sequence[MenuRow], palette: ColorTheme) -> list[ChoiceLabel]:
    name_width = max(len(row.song.name) for row in rows)
    return [
        (
            (palette.muted, RECENT_MARKER if row.is_recent else NOT_RECENT_MARKER),
            (palette.text, row.song.name.ljust(name_width)),
            ("", COLUMN_GAP),
            (palette.muted, _artist_or_folder(row.song)),
        )
        for row in rows
    ]


def render_hidden_songs_hint(hidden_count: int, texts: Texts) -> Text:
    return command_hint(texts.more_songs_hint, texts.menu_command.signature, count=hidden_count)


def _artist_or_folder(song: Song) -> str:
    return song.artist or song.path.parent.name
