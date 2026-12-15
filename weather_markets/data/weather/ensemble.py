# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from weather_markets.data.http import HttpClient
from weather_markets.data.weather.met_norway import MetNorwayClient
from weather_markets.data.weather.nws import NwsClient
from weather_markets.data.weather.open_meteo import OpenMeteoClient
from weather_markets.data.weather.open_meteo_ensemble import (
    OpenMeteoEnsembleClient,
)
from weather_markets.data.weather.openweather import OpenWeatherClient
from weather_markets.data.weather.visual_crossing import VisualCrossingClient
from weather_markets.data.weather.weatherapi import WeatherApiClient

class WeatherEnsembleClient:
    def __init__(self):
        self.http = HttpClient()
        self.daily_sources = [
            OpenMeteoClient(self.http),
            MetNorwayClient(self.http),
            NwsClient(self.http),
            OpenWeatherClient(self.http),
            VisualCrossingClient(self.http),
            WeatherApiClient(self.http),
        ]
        self.ensemble_source = OpenMeteoEnsembleClient(self.http)

    def get_temperature_bundle(self, location, date):
        daily = []
        hourly = []

        for source in self.daily_sources:
            try:
                daily.extend(
                    source.get_temperature_forecasts(
                        location["latitude"],
                        location["longitude"],
                        date,
                        location["timezone"],
                    )
                )
            except Exception:
                continue

        try:
            ensemble = self.ensemble_source.get_temperature_bundle(
                location["latitude"],
                location["longitude"],
                date,
                location["timezone"],
            )
            hourly.extend(ensemble["hourly"])
            daily.extend(self._aggregate_ensemble(ensemble["daily"]))
        except Exception:
            pass

        return {
            "daily": daily,
            "hourly": hourly,
        }

    def get_temperature_forecasts(self, location, date):
        return self.get_temperature_bundle(location, date)["daily"]

    def close(self):
        self.http.close()

    def _aggregate_ensemble(self, forecasts):
        if not forecasts:
            return []

        values = [item["maximum_c"] for item in forecasts]
        minimums = [
            item["minimum_c"]
            for item in forecasts
            if item.get("minimum_c") is not None
        ]

        values = sorted(values)
        low_index = max(int(len(values) * 0.1), 0)
        high_index = min(int(len(values) * 0.9), len(values) - 1)

        return [
            {
                "source": "Open-Meteo Ensemble Median",
                "model": "open_meteo_ensemble",
                "maximum_c": values[len(values) // 2],
                "minimum_c": min(minimums) if minimums else None,
                "low_c": values[low_index],
                "high_c": values[high_index],
                "ensemble_size": len(values),
            }
        ]