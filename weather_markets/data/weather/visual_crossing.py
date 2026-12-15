# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from urllib.parse import quote

from weather_markets.config import (
    VISUAL_CROSSING_API_KEY,
    VISUAL_CROSSING_URL,
)
from weather_markets.data.http import HttpClient

class VisualCrossingClient:
    def __init__(self, http=None, api_key=None):
        self.http = http or HttpClient()
        self.owns_http = http is None
        self.api_key = api_key or VISUAL_CROSSING_API_KEY

    def get_temperature_forecasts(self, latitude, longitude, date, timezone):
        if not self.api_key:
            return []

        location = quote(f"{latitude},{longitude}", safe=",")
        payload = self.http.get_json(
            f"{VISUAL_CROSSING_URL}/{location}/{date}/{date}",
            params={
                "key": self.api_key,
                "unitGroup": "metric",
                "include": "days",
                "contentType": "json",
            },
        )

        days = payload.get("days", [])

        if not days:
            return []

        day = days[0]
        maximum = day.get("tempmax")
        minimum = day.get("tempmin")

        if maximum is None:
            return []

        deviation = day.get("tempmaxsigma")
        deviation = float(deviation) if deviation is not None else 1.5

        return [
            {
                "source": "Visual Crossing",
                "model": "visual_crossing",
                "maximum_c": float(maximum),
                "minimum_c": float(minimum) if minimum is not None else None,
                "low_c": float(maximum) - deviation,
                "high_c": float(maximum) + deviation,
            }
        ]

    def close(self):
        if self.owns_http:
            self.http.close()