"""Cliente HTTP con urllib que pide JSON y devuelve nada si la red o la respuesta fallan."""
import json
from typing import Mapping
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from lyrish import __version__

USER_AGENT = f"Lyrish v{__version__}"
TIMEOUT_SECONDS = 5


class UrllibJsonClient:
    def get_json(self, url: str, params: Mapping[str, str]) -> object | None:
        request = Request(f"{url}?{urlencode(params)}", headers={"User-Agent": USER_AGENT})
        try:
            with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                return json.load(response)
        except (OSError, ValueError):
            return None
