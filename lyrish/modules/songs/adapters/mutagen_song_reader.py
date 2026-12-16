"""Lee título, artista, duración y letra incrustada de un audio con mutagen."""
from pathlib import Path

import mutagen
from mutagen import MutagenError

from lyrish.modules.songs.models import Song
from lyrish.modules.songs.tag_fields import ARTIST_KEYS, LYRICS_KEYS, TITLE_KEYS, find_text


class MutagenSongReader:
    def read(self, path: Path) -> Song:
        try:
            audio = mutagen.File(str(path))
        except MutagenError:
            return Song(path)
        if audio is None:
            return Song(path)
        tags = list(audio.tags.items()) if audio.tags else []
        return Song(
            path=path,
            title=find_text(tags, TITLE_KEYS),
            artist=find_text(tags, ARTIST_KEYS),
            duration_seconds=audio.info.length or None,
            embedded_lyrics=find_text(tags, LYRICS_KEYS),
        )
