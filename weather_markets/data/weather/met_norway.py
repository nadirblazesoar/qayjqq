# free signals: https://194-242-56-10.sslip.io/m/gh
from datetime import datetime
from zoneinfo import ZoneInfo

from weather_markets.config import MET_NORWAY_URL
from weather_markets.data.http import HttpClient


class MetNorwayClient:
    def __init__(self, http=None):
        self.http = http or HttpClient()
        self.owns_http = http is None

    def get_temperature_forecasts(self, latitude, longitude, date, timezone):
        payload = self.http.get_json(
            f"{MET_NORWAY_URL}/compact",
            params={
                "lat": latitude,
                "lon": longitude,
            },
        )

        values = []
        zone = ZoneInfo(timezone)

        for item in payload.get("properties", {}).get("timeseries", []):
            timestamp = item.get("time")

            if not timestamp:
                continue

            local_time = datetime.fromisoformat(
                timestamp.replace("Z", "+00:00")
            ).astimezone(zone)

            if local_time.date().isoformat() != date:
                continue

            details = item.get("data", {}).get("instant", {}).get("details", {})
            temperature = details.get("air_temperature")

            if temperature is not None:
                values.append(float(temperature))

        if not values:
            return []

        maximum = max(values)
        minimum = min(values)

        return [
            {
                "source": "MET Norway",
                "model": "met_locationforecast",
                "maximum_c": maximum,
                "minimum_c": minimum,
                "low_c": maximum - 1.8,
                "high_c": maximum + 1.8,
            }
        ]

    def close(self):
        if self.owns_http:
            self.http.close()

