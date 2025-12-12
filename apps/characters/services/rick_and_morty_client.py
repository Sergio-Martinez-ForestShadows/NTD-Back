import requests
from typing import Iterable, Dict, Any


BASE_URL = "https://rickandmortyapi.com/api/character"


def fetch_all_characters() -> Iterable[Dict[str, Any]]:
    """
    Retrieves all characters by paginating the Rick & Morty API.
    Returns an iterable of dicts as they come from the API.
    """
    url = BASE_URL
    while url:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        for character in data.get("results", []):
            yield character
        url = data.get("info", {}).get("next")