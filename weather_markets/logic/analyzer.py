# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import pandas as pd

from weather_markets.data.geocoding import GeocodingClient
from weather_markets.data.polymarket import PolymarketClient
from weather_markets.data.weather.ensemble import WeatherEnsembleClient
from weather_markets.logic.prediction_insights import (
    build_prediction_insights,
    build_scenarios,
    build_sensitivity_frame,
    build_source_probability_frame,
)
from weather_markets.logic.temperature import (
    add_model_probabilities,
    build_density,
    build_forecast_frame,
    build_history_frame,
    build_market_frame,
    build_summary,
    parse_event_date,
    parse_event_location,
)

def analyze_temperature_market(slug, include_history=True):
    polymarket = PolymarketClient()
    geocoding = GeocodingClient()
    weather = WeatherEnsembleClient()

    try:
        event = polymarket.get_event_by_slug(slug)
        location_name = parse_event_location(event)
        target_date = parse_event_date(event)
        location = geocoding.resolve(location_name)
        bundle = weather.get_temperature_bundle(location, target_date)
        forecast_frame = build_forecast_frame(bundle["daily"])
        hourly_frame = build_hourly_frame(bundle["hourly"])
        market_frame = build_market_frame(event)
        market_frame = add_model_probabilities(
            market_frame,
            forecast_frame,
        )
        density_frame = build_density(
            forecast_frame,
            market_frame,
        )

        histories = {}

        if include_history:
            histories = polymarket.get_event_price_histories(
                event,
                interval="max",
                fidelity=30,
            )

        history_frame = build_history_frame(event, histories)
        summary = build_summary(
            event,
            location,
            market_frame,
            forecast_frame,
        )
        source_probabilities = build_source_probability_frame(
            market_frame,
            forecast_frame,
        )
        sensitivity = build_sensitivity_frame(
            market_frame,
            forecast_frame,
        )
        scenarios = build_scenarios(
            market_frame,
            forecast_frame,
        )
        insights = build_prediction_insights(
            market_frame,
            forecast_frame,
            summary,
        )

        return {
            "event": event,
            "location": location,
            "summary": summary,
            "insights": insights,
            "markets": market_frame,
            "forecasts": forecast_frame,
            "hourly": hourly_frame,
            "density": density_frame,
            "history": history_frame,
            "source_probabilities": source_probabilities,
            "sensitivity": sensitivity,
            "scenarios": scenarios,
        }
    finally:
        polymarket.close()
        geocoding.close()
        weather.close()

def build_hourly_frame(rows):
    frame = pd.DataFrame(rows)

    if frame.empty:
        return pd.DataFrame(
            columns=[
                "source",
                "member",
                "member_index",
                "timestamp",
                "temperature_c",
            ]
        )

    frame["timestamp"] = pd.to_datetime(frame["timestamp"])
    frame["temperature_c"] = pd.to_numeric(
        frame["temperature_c"],
        errors="coerce",
    )

    return frame.dropna(
        subset=["timestamp", "temperature_c"]
    ).sort_values(["member", "timestamp"]).reset_index(drop=True)