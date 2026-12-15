from weather_markets.config import OPEN_METEO_URL
from weather_markets.data.http import HttpClient


class OpenMeteoClient:
    models = [
        ("Open-Meteo Best Match", "best_match"),
        ("ECMWF IFS", "ecmwf_ifs025"),
        ("GFS Global", "gfs_global"),
        ("ICON Global", "icon_global"),
        ("GEM Global", "gem_global"),
    ]

    def __init__(self, http=None):
        self.http = http or HttpClient()
        self.owns_http = http is None

    def get_temperature_forecasts(self, latitude, longitude, date, timezone):
        forecasts = []

        for source_name, model in self.models:
            try:
                payload = self.http.get_json(
                    f"{OPEN_METEO_URL}/v1/forecast",
                    params={
                        "latitude": latitude,
                        "longitude": longitude,
                        "daily": "temperature_2m_max,temperature_2m_min",
                        "temperature_unit": "celsius",
                        "timezone": timezone,
                        "start_date": date,
                        "end_date": date,
                        "models": model,
                    },
                )

                daily = payload.get("daily", {})
                dates = daily.get("time", [])

                if date not in dates:
                    continue

                index = dates.index(date)
                maximum = daily.get("temperature_2m_max", [])[index]
                minimum = daily.get("temperature_2m_min", [])[index]

                if maximum is None:
                    continue

                forecasts.append(
                    {
                        "source": source_name,
                        "model": model,
                        "maximum_c": float(maximum),
                        "minimum_c": float(minimum) if minimum is not None else None,
                        "low_c": float(maximum) - 1.5,
                        "high_c": float(maximum) + 1.5,
                    }
                )
            except Exception:
                continue

        return forecasts

    def close(self):
        if self.owns_http:
            self.http.close()

