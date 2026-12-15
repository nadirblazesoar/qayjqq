# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import json

from weather_markets.config import CLOB_API_URL, GAMMA_API_URL
from weather_markets.data.http import HttpClient


class PolymarketClient:
    def __init__(self, http=None):
        self.http = http or HttpClient()
        self.owns_http = http is None

    def get_event_by_slug(self, slug):
        return self.http.get_json(f"{GAMMA_API_URL}/events/slug/{slug}")

    def get_price_history(self, token_id, interval="max", fidelity=60):
        payload = self.http.get_json(
            f"{CLOB_API_URL}/prices-history",
            params={
                "market": token_id,
                "interval": interval,
                "fidelity": fidelity,
            },
        )
        return payload.get("history", [])

    def get_event_price_histories(self, event, interval="max", fidelity=60):
        histories = {}

        for market in event.get("markets", []):
            token_ids = self._json_list(market.get("clobTokenIds"))
            outcomes = self._json_list(market.get("outcomes"))

            if not token_ids:
                continue

            yes_index = 0

            if outcomes:
                normalized = [str(value).strip().lower() for value in outcomes]
                if "yes" in normalized:
                    yes_index = normalized.index("yes")

            if yes_index >= len(token_ids):
                continue

            token_id = token_ids[yes_index]

            try:
                histories[market.get("id")] = self.get_price_history(
                    token_id,
                    interval,
                    fidelity,
                )
            except Exception:
                histories[market.get("id")] = []

        return histories

    def close(self):
        if self.owns_http:
            self.http.close()

    def _json_list(self, value):
        if isinstance(value, list):
            return value

        if not value:
            return []

        try:
            parsed = json.loads(value)
            return parsed if isinstance(parsed, list) else []
        except Exception:
            return []

