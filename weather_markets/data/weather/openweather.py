# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from datetime import datetime
from zoneinfo import ZoneInfo

from weather_markets.config import OPENWEATHER_API_KEY, OPENWEATHER_URL
from weather_markets.data.http import HttpClient

class OpenWeatherClient:
    def __init__(self, http=None, api_key=None):
        self.http = http or HttpClient()
        self.owns_http = http is None
        self.api_key = api_key or OPENWEATHER_API_KEY

    def get_temperature_forecasts(self, latitude, longitude, date, timezone):
        if not self.api_key:
            return []

        payload = self.http.get_json(
            f"{OPENWEATHER_URL}/forecast",
            params={
                "lat": latitude,
                "lon": longitude,
                "appid": self.api_key,
                "units": "metric",
            },
        )

        zone = ZoneInfo(timezone)
        values = []

        for item in payload.get("list", []):
            timestamp = item.get("dt")

            if timestamp is None:
                continue

            local_time = datetime.fromtimestamp(timestamp, zone)

            if local_time.date().isoformat() != date:
                continue

            main = item.get("main", {})
            temperature = main.get("temp")
            forecast_high = main.get("temp_max")

            if temperature is not None:
                values.append(float(temperature))

            if forecast_high is not None:
                values.append(float(forecast_high))

        if not values:
            return []

        maximum = max(values)

        return [
            {
                "source": "OpenWeather",
                "model": "openweather_global",
                "maximum_c": maximum,
                "minimum_c": min(values),
                "low_c": maximum - 1.8,
                "high_c": maximum + 1.8,
            }
        ]

    def close(self):
        if self.owns_http:
            self.http.close()