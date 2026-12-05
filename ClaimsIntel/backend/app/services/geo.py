"""Distance helper (standard haversine formula)."""
from math import asin, cos, radians, sin, sqrt


def distance_km(a: tuple[float, float], b: tuple[float, float]) -> float:
    (la1, lo1), (la2, lo2) = a, b
    h = sin(radians(la2 - la1) / 2) ** 2 + cos(radians(la1)) * cos(radians(la2)) * sin(radians(lo2 - lo1) / 2) ** 2
    return round(2 * 6371 * asin(sqrt(h)), 1)
