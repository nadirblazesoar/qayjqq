# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import httpx

from weather_markets.config import HTTP_TIMEOUT, USER_AGENT


class HttpClient:
    def __init__(self):
        self.client = httpx.Client(
            timeout=HTTP_TIMEOUT,
            follow_redirects=True,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/json",
            },
        )

    def get_json(self, url, params=None, headers=None):
        response = self.client.get(url, params=params, headers=headers)
        response.raise_for_status()
        return response.json()

    def close(self):
        self.client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

