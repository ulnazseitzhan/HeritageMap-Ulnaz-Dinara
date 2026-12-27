"""Loads, validates and filters heritage sites."""
import json
from dataclasses import dataclass
from pathlib import Path

from .geo import haversine_km

DATA_FILE = Path(__file__).parent.parent / "data" / "sites.json"

# Rough box around Akmola Region. It catches typing errors such as swapped
# latitude and longitude; it is not the official boundary.
LAT_RANGE = (49.5, 54.5)
LON_RANGE = (65.0, 75.0)


@dataclass(frozen=True)
class Site:
    id: str
    name: str
    name_ru: str
    district: str
    theme: str
    period: str
    lat: float
    lon: float
    source: str
    verified: bool
    description: str
    visit_minutes: int


def validate(sites):
    """Raise ValueError if the data set cannot be trusted by the router."""
    seen = set()
    for s in sites:
        if s.id in seen:
            raise ValueError(f"duplicate id: {s.id}")
        seen.add(s.id)
        if not (LAT_RANGE[0] <= s.lat <= LAT_RANGE[1]
                and LON_RANGE[0] <= s.lon <= LON_RANGE[1]):
            raise ValueError(f"{s.id}: coordinates outside Akmola Region")
        if not s.source.startswith("https://"):
            raise ValueError(f"{s.id}: source link is missing")
    return sites


def load_sites(path=DATA_FILE):
    with open(path, encoding="utf-8") as f:
        return validate([Site(**row) for row in json.load(f)])


def filter_sites(sites, theme=None, district=None):
    return [s for s in sites
            if (theme is None or s.theme == theme)
            and (district is None or s.district == district)]


def nearby(sites, lat, lon, radius_km):
    """Sites within radius_km of a point, nearest first."""
    pairs = [(haversine_km(lat, lon, s.lat, s.lon), s) for s in sites]
    return [s for d, s in sorted(pairs, key=lambda p: p[0]) if d <= radius_km]
