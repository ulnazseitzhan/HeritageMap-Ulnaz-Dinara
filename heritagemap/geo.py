"""Distance calculations on the Earth's surface."""
from math import asin, cos, radians, sin, sqrt

EARTH_RADIUS_KM = 6371.0


def haversine_km(lat1, lon1, lat2, lon2):
    """Great-circle distance between two points, in kilometres."""
    lat1, lon1, lat2, lon2 = map(radians, (lat1, lon1, lat2, lon2))
    a = (sin((lat2 - lat1) / 2) ** 2
         + cos(lat1) * cos(lat2) * sin((lon2 - lon1) / 2) ** 2)
    return 2 * EARTH_RADIUS_KM * asin(min(1.0, sqrt(a)))


def distance_matrix(sites):
    """matrix[i][j] = distance from sites[i] to sites[j]."""
    return [[haversine_km(a.lat, a.lon, b.lat, b.lon) for b in sites]
            for a in sites]
