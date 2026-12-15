# free signals: https://194-242-56-10.sslip.io/m/gh
from weather_markets.config import OPEN_METEO_GEOCODING_URL
from weather_markets.data.http import HttpClient


class GeocodingClient:
    def __init__(self, http=None):
        self.http = http or HttpClient()
        self.owns_http = http is None

    def search(self, location, count=10):
        payload = self.http.get_json(
            f"{OPEN_METEO_GEOCODING_URL}/v1/search",
            params={
                "name": location,
                "count": count,
                "language": "en",
                "format": "json",
            },
        )
        return payload.get("results", [])

    def resolve(self, location):
        results = self.search(location)

        if not results:
            raise ValueError(f"Location not found: {location}")

        ranked = sorted(
            results,
            key=lambda item: (
                item.get("feature_code") in {"PPLC", "PPLA", "PPLA2"},
                item.get("population") or 0,
            ),
            reverse=True,
        )

        item = ranked[0]

        return {
            "name": item.get("name", location),
            "country": item.get("country"),
            "admin1": item.get("admin1"),
            "latitude": float(item["latitude"]),
            "longitude": float(item["longitude"]),
            "timezone": item.get("timezone", "UTC"),
            "elevation": item.get("elevation"),
        }

    def close(self):
        if self.owns_http:
            self.http.close()

