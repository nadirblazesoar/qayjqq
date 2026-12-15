# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from datetime import datetime

import pandas as pd

from weather_markets.config import OPEN_METEO_ENSEMBLE_URL
from weather_markets.data.http import HttpClient

class OpenMeteoEnsembleClient:
    def __init__(self, http=None):
        self.http = http or HttpClient()
        self.owns_http = http is None

    def get_temperature_bundle(self, latitude, longitude, date, timezone):
        payload = self.http.get_json(
            f"{OPEN_METEO_ENSEMBLE_URL}/v1/ensemble",
            params={
                "latitude": latitude,
                "longitude": longitude,
                "hourly": "temperature_2m",
                "temperature_unit": "celsius",
                "timezone": timezone,
                "start_date": date,
                "end_date": date,
            },
        )

        hourly = payload.get("hourly", {})
        times = hourly.get("time", [])
        member_keys = [
            key
            for key in hourly
            if key == "temperature_2m"
            or key.startswith("temperature_2m_member")
        ]

        hourly_rows = []
        daily_rows = []

        for member_index, key in enumerate(member_keys):
            values = hourly.get(key, [])
            valid_values = []

            for timestamp, value in zip(times, values):
                if value is None:
                    continue

                parsed = pd.Timestamp(timestamp)

                if parsed.date().isoformat() != date:
                    continue

                value = float(value)
                valid_values.append(value)
                hourly_rows.append(
                    {
                        "source": "Open-Meteo Ensemble",
                        "member": key,
                        "member_index": member_index,
                        "timestamp": parsed,
                        "temperature_c": value,
                    }
                )

            if valid_values:
                daily_rows.append(
                    {
                        "source": f"Open-Meteo {key}",
                        "model": "open_meteo_ensemble",
                        "member": key,
                        "maximum_c": max(valid_values),
                        "minimum_c": min(valid_values),
                        "low_c": max(valid_values) - 1,
                        "high_c": max(valid_values) + 1,
                    }
                )

        return {
            "daily": daily_rows,
            "hourly": hourly_rows,
            "generation_time": datetime.utcnow().isoformat(),
        }

    def close(self):
        if self.owns_http:
            self.http.close()