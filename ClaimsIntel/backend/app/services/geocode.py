"""Address geocoding (MOCK). Real setup: Google Maps Geocoding API with GOOGLE_MAPS_API_KEY
(server-side key; the browser key is for the map widget only).

    GET https://maps.googleapis.com/maps/api/geocode/json?address=...&key=<GOOGLE_MAPS_API_KEY>
"""
_MOCK_PLACES = {"pune": (18.5204, 73.8567), "mumbai": (19.0760, 72.8777), "delhi": (28.6139, 77.2090)}


def geocode(address: str) -> dict:
    key = address.strip().lower().split(",")[0]
    lat, lng = _MOCK_PLACES.get(key, (20.5937, 78.9629))  # default: centre of India
    return {"address": address, "lat": lat, "lng": lng, "mock": True}
