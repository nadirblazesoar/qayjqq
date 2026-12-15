# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import json
import re
from datetime import date as date_type
from datetime import datetime, timezone

import numpy as np
import pandas as pd
from scipy.stats import norm

from weather_markets.config import DEFAULT_TEMPERATURE_SIGMA


def parse_event_location(event):
    title = event.get("title", "")
    patterns = [
        r"temperature\s+in\s+(.+?)\s+on\s+",
        r"temperature\s+at\s+(.+?)\s+on\s+",
        r"in\s+(.+?)\s+on\s+[A-Z][a-z]+\s+\d+",
    ]

    for pattern in patterns:
        match = re.search(pattern, title, re.IGNORECASE)

        if match:
            return match.group(1).strip(" ?")

    series = event.get("series", [])

    if series:
        title = series[0].get("title", "")
        title = re.sub(r"\s+Daily Weather$", "", title, flags=re.IGNORECASE)

        if title:
            return title.strip()

    raise ValueError("Unable to parse event location")


def parse_event_date(event):
    value = event.get("eventDate") or event.get("endDate")

    if not value:
        title = event.get("title", "")
        match = re.search(
            r"on\s+([A-Z][a-z]+\s+\d{1,2}(?:,\s*|\s+)\d{4})",
            title,
        )

        if match:
            return datetime.strptime(
                match.group(1).replace(",", ""),
                "%B %d %Y",
            ).date().isoformat()

        raise ValueError("Unable to parse event date")

    return str(value)[:10]


def parse_json_list(value):
    if isinstance(value, list):
        return value

    if not value:
        return []

    try:
        parsed = json.loads(value)
        return parsed if isinstance(parsed, list) else []
    except Exception:
        return []


def get_yes_probability(market):
    outcomes = parse_json_list(market.get("outcomes"))
    prices = parse_json_list(market.get("outcomePrices"))

    if not prices:
        return np.nan

    normalized = [str(value).strip().lower() for value in outcomes]
    index = normalized.index("yes") if "yes" in normalized else 0

    if index >= len(prices):
        return np.nan

    return float(prices[index])


def parse_temperature_number(value):
    match = re.search(r"(-?\d+(?:\.\d+)?)\s*°?\s*([CF])?", value, re.IGNORECASE)

    if not match:
        return None

    number = float(match.group(1))
    unit = (match.group(2) or "C").upper()

    if unit == "F":
        number = (number - 32) * 5 / 9

    return number


def parse_temperature_bracket(label):
    normalized = (
        label.replace("º", "°")
        .replace("℃", "°C")
        .replace("℉", "°F")
        .strip()
    )

    numbers = re.findall(
        r"-?\d+(?:\.\d+)?\s*°?\s*[CF]?",
        normalized,
        re.IGNORECASE,
    )
    values = [parse_temperature_number(number) for number in numbers]
    values = [value for value in values if value is not None]
    lower_text = normalized.lower()

    if not values:
        return -np.inf, np.inf

    if any(token in lower_text for token in ["or below", "or less", "under", "below"]):
        return -np.inf, values[0] + 0.5

    if any(token in lower_text for token in ["or higher", "or more", "above", "over"]):
        return values[0] - 0.5, np.inf

    if len(values) >= 2:
        low = min(values)
        high = max(values)
        return low - 0.5, high + 0.5

    return values[0] - 0.5, values[0] + 0.5


def build_market_frame(event):
    rows = []

    for market in event.get("markets", []):
        label = (
            market.get("groupItemTitle")
            or market.get("question")
            or market.get("slug")
            or market.get("id")
        )
        lower, upper = parse_temperature_bracket(label)

        rows.append(
            {
                "market_id": market.get("id"),
                "label": label,
                "lower_c": lower,
                "upper_c": upper,
                "market_probability": get_yes_probability(market),
                "liquidity": float(
                    market.get("liquidityNum")
                    or market.get("liquidity")
                    or 0
                ),
                "volume": float(
                    market.get("volumeNum")
                    or market.get("volume")
                    or 0
                ),
                "best_bid": to_float(market.get("bestBid")),
                "best_ask": to_float(market.get("bestAsk")),
                "last_trade": to_float(market.get("lastTradePrice")),
                "spread": to_float(market.get("spread")),
                "one_day_change": to_float(market.get("oneDayPriceChange")),
            }
        )

    frame = pd.DataFrame(rows)

    if frame.empty:
        raise ValueError("Event contains no markets")

    frame = frame.sort_values(["lower_c", "upper_c"]).reset_index(drop=True)
    total = frame["market_probability"].sum()

    if np.isfinite(total) and total > 0:
        frame["market_probability_normalized"] = (
            frame["market_probability"] / total
        )
    else:
        frame["market_probability_normalized"] = frame["market_probability"]

    return frame


def build_forecast_frame(forecasts):
    frame = pd.DataFrame(forecasts)

    if frame.empty:
        raise ValueError("No weather forecasts available")

    for column in ["maximum_c", "minimum_c", "low_c", "high_c"]:
        if column not in frame:
            frame[column] = np.nan
        frame[column] = pd.to_numeric(frame[column], errors="coerce")

    frame = frame.dropna(subset=["maximum_c"]).reset_index(drop=True)
    frame["sigma_c"] = (
        (frame["high_c"] - frame["low_c"]).abs() / 3.92
    ).clip(lower=0.65)

    frame["sigma_c"] = frame["sigma_c"].fillna(DEFAULT_TEMPERATURE_SIGMA)

    if frame.empty:
        raise ValueError("No valid temperature forecasts available")

    return frame


def mixture_probability(lower, upper, forecast_frame):
    probabilities = []

    for row in forecast_frame.itertuples():
        lower_probability = 0 if np.isneginf(lower) else norm.cdf(
            lower,
            loc=row.maximum_c,
            scale=row.sigma_c,
        )
        upper_probability = 1 if np.isposinf(upper) else norm.cdf(
            upper,
            loc=row.maximum_c,
            scale=row.sigma_c,
        )
        probabilities.append(max(upper_probability - lower_probability, 0))

    return float(np.mean(probabilities))


def add_model_probabilities(market_frame, forecast_frame):
    frame = market_frame.copy()
    frame["model_probability"] = frame.apply(
        lambda row: mixture_probability(
            row["lower_c"],
            row["upper_c"],
            forecast_frame,
        ),
        axis=1,
    )

    total = frame["model_probability"].sum()

    if total > 0:
        frame["model_probability_normalized"] = frame["model_probability"] / total
    else:
        frame["model_probability_normalized"] = frame["model_probability"]

    frame["edge"] = (
        frame["model_probability_normalized"]
        - frame["market_probability_normalized"]
    )
    frame["absolute_edge"] = frame["edge"].abs()
    frame["fair_yes_price"] = frame["model_probability_normalized"]
    frame["market_yes_price"] = frame["market_probability"]
    frame["expected_value_per_dollar"] = np.where(
        frame["market_probability"] > 0,
        frame["model_probability_normalized"] / frame["market_probability"] - 1,
        np.nan,
    )
    frame["confidence_weighted_edge"] = (
        frame["edge"]
        * np.log1p(frame["liquidity"])
        / np.log1p(max(frame["liquidity"].max(), 1))
    )

    return frame


def build_density(forecast_frame, market_frame):
    finite_values = []

    for value in market_frame["lower_c"]:
        if np.isfinite(value):
            finite_values.append(value)

    for value in market_frame["upper_c"]:
        if np.isfinite(value):
            finite_values.append(value)

    finite_values.extend(forecast_frame["maximum_c"].tolist())
    minimum = min(finite_values) - 4
    maximum = max(finite_values) + 4
    temperatures = np.linspace(minimum, maximum, 800)
    densities = []

    for row in forecast_frame.itertuples():
        density = norm.pdf(
            temperatures,
            loc=row.maximum_c,
            scale=row.sigma_c,
        )
        densities.append(density)

    mixture = np.mean(densities, axis=0)

    return pd.DataFrame(
        {
            "temperature_c": temperatures,
            "density": mixture,
        }
    )


def build_history_frame(event, histories):
    rows = []
    market_labels = {
        str(market.get("id")): (
            market.get("groupItemTitle")
            or market.get("question")
            or market.get("id")
        )
        for market in event.get("markets", [])
    }

    for market_id, history in histories.items():
        for point in history:
            timestamp = point.get("t")
            price = point.get("p")

            if timestamp is None or price is None:
                continue

            rows.append(
                {
                    "market_id": str(market_id),
                    "label": market_labels.get(str(market_id), str(market_id)),
                    "timestamp": pd.to_datetime(
                        timestamp,
                        unit="s",
                        utc=True,
                    ),
                    "price": float(price),
                }
            )

    if not rows:
        return pd.DataFrame(
            columns=["market_id", "label", "timestamp", "price"]
        )

    return pd.DataFrame(rows).sort_values("timestamp").reset_index(drop=True)


def build_summary(event, location, market_frame, forecast_frame):
    weights = 1 / np.square(forecast_frame["sigma_c"])
    weighted_mean = np.average(forecast_frame["maximum_c"], weights=weights)
    disagreement = forecast_frame["maximum_c"].std(ddof=0)
    highest_edge = market_frame.loc[market_frame["edge"].idxmax()]
    lowest_edge = market_frame.loc[market_frame["edge"].idxmin()]
    target = parse_event_date(event)
    target_date = date_type.fromisoformat(target)
    now_date = datetime.now(timezone.utc).date()
    horizon_days = (target_date - now_date).days

    return {
        "event_id": event.get("id"),
        "slug": event.get("slug"),
        "title": event.get("title"),
        "target_date": target,
        "horizon_days": horizon_days,
        "location": location,
        "ensemble_mean_c": float(forecast_frame["maximum_c"].mean()),
        "weighted_mean_c": float(weighted_mean),
        "ensemble_median_c": float(forecast_frame["maximum_c"].median()),
        "ensemble_min_c": float(forecast_frame["maximum_c"].min()),
        "ensemble_max_c": float(forecast_frame["maximum_c"].max()),
        "model_disagreement_c": float(disagreement),
        "source_count": int(len(forecast_frame)),
        "market_count": int(len(market_frame)),
        "total_liquidity": float(market_frame["liquidity"].sum()),
        "total_volume": float(market_frame["volume"].sum()),
        "largest_positive_edge": {
            "label": highest_edge["label"],
            "edge": float(highest_edge["edge"]),
        },
        "largest_negative_edge": {
            "label": lowest_edge["label"],
            "edge": float(lowest_edge["edge"]),
        },
    }


def to_float(value):
    try:
        return float(value)
    except Exception:
        return np.nan

