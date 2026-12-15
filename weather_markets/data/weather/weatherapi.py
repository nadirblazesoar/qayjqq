# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from weather_markets.config import WEATHERAPI_KEY, WEATHERAPI_URL
from weather_markets.data.http import HttpClient


class WeatherApiClient:
    def __init__(self, http=None, api_key=None):
        self.http = http or HttpClient()
        self.owns_http = http is None
        self.api_key = api_key or WEATHERAPI_KEY

    def get_temperature_forecasts(self, latitude, longitude, date, timezone=None):
        if not self.api_key:
            return []

        payload = self.http.get_json(
            f"{WEATHERAPI_URL}/forecast.json",
            params={
                "key": self.api_key,
                "q": f"{latitude},{longitude}",
                "days": 14,
                "aqi": "no",
                "alerts": "no",
            },
        )

        for item in payload.get("forecast", {}).get("forecastday", []):
            if item.get("date") != date:
                continue

            day = item.get("day", {})
            maximum = day.get("maxtemp_c")
            minimum = day.get("mintemp_c")

            if maximum is None:
                return []

            return [
                {
                    "source": "WeatherAPI",
                    "model": "weatherapi_consensus",
                    "maximum_c": float(maximum),
                    "minimum_c": float(minimum) if minimum is not None else None,
                    "low_c": float(maximum) - 1.7,
                    "high_c": float(maximum) + 1.7,
                }
            ]

        return []

    def close(self):
        if self.owns_http:
            self.http.close()

