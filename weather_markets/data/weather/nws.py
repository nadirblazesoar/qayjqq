# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from datetime import datetime
from zoneinfo import ZoneInfo

from weather_markets.config import NWS_API_URL
from weather_markets.data.http import HttpClient

class NwsClient:
    def __init__(self, http=None):
        self.http = http or HttpClient()
        self.owns_http = http is None

    def get_temperature_forecasts(self, latitude, longitude, date, timezone):
        point = self.http.get_json(
            f"{NWS_API_URL}/points/{latitude:.4f},{longitude:.4f}"
        )
        properties = point.get("properties", {})
        hourly_url = properties.get("forecastHourly")

        if not hourly_url:
            return []

        forecast = self.http.get_json(hourly_url)
        values = []
        zone = ZoneInfo(timezone)

        for period in forecast.get("properties", {}).get("periods", []):
            start_time = period.get("startTime")
            temperature = period.get("temperature")

            if start_time is None or temperature is None:
                continue

            local_time = datetime.fromisoformat(start_time).astimezone(zone)

            if local_time.date().isoformat() != date:
                continue

            unit = period.get("temperatureUnit", "F").upper()
            value = float(temperature)

            if unit == "F":
                value = (value - 32) * 5 / 9

            values.append(value)

        if not values:
            return []

        maximum = max(values)

        return [
            {
                "source": "NOAA National Weather Service",
                "model": "nws_official",
                "maximum_c": maximum,
                "minimum_c": min(values),
                "low_c": maximum - 1.3,
                "high_c": maximum + 1.3,
            }
        ]

    def close(self):
        if self.owns_http:
            self.http.close()