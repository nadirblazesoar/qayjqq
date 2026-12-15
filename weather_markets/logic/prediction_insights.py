# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import numpy as np
import pandas as pd
from scipy.stats import norm

def build_source_probability_frame(markets, forecasts):
    rows = []

    for forecast in forecasts.itertuples():
        for market in markets.itertuples():
            lower_probability = (
                0
                if np.isneginf(market.lower_c)
                else norm.cdf(
                    market.lower_c,
                    loc=forecast.maximum_c,
                    scale=forecast.sigma_c,
                )
            )
            upper_probability = (
                1
                if np.isposinf(market.upper_c)
                else norm.cdf(
                    market.upper_c,
                    loc=forecast.maximum_c,
                    scale=forecast.sigma_c,
                )
            )

            rows.append(
                {
                    "source": forecast.source,
                    "label": market.label,
                    "probability": max(
                        float(upper_probability - lower_probability),
                        0,
                    ),
                }
            )

    frame = pd.DataFrame(rows)

    if frame.empty:
        return frame

    totals = frame.groupby("source")["probability"].transform("sum")
    frame["probability"] = np.where(
        totals > 0,
        frame["probability"] / totals,
        frame["probability"],
    )

    return frame

def build_sensitivity_frame(markets, forecasts):
    target = markets.loc[markets["absolute_edge"].idxmax()]
    ensemble_mean = forecasts["maximum_c"].mean()
    biases = np.linspace(-3, 3, 25)
    sigmas = np.linspace(0.5, 4, 25)
    rows = []

    for sigma in sigmas:
        for bias in biases:
            mean = ensemble_mean + bias
            lower_probability = (
                0
                if np.isneginf(target["lower_c"])
                else norm.cdf(
                    target["lower_c"],
                    loc=mean,
                    scale=sigma,
                )
            )
            upper_probability = (
                1
                if np.isposinf(target["upper_c"])
                else norm.cdf(
                    target["upper_c"],
                    loc=mean,
                    scale=sigma,
                )
            )
            probability = max(
                float(upper_probability - lower_probability),
                0,
            )

            rows.append(
                {
                    "label": target["label"],
                    "bias_c": float(bias),
                    "sigma_c": float(sigma),
                    "probability": probability,
                    "edge": probability
                    - target["market_probability_normalized"],
                }
            )

    return pd.DataFrame(rows)

def build_scenarios(markets, forecasts):
    ensemble_mean = forecasts["maximum_c"].mean()
    ensemble_sigma = max(
        forecasts["maximum_c"].std(ddof=0),
        forecasts["sigma_c"].mean(),
        0.7,
    )

    scenarios = [
        ("Cool", ensemble_mean - ensemble_sigma, 0.2),
        ("Base", ensemble_mean, 0.6),
        ("Hot", ensemble_mean + ensemble_sigma, 0.2),
    ]

    rows = []

    for name, temperature, weight in scenarios:
        matching = markets[
            (markets["lower_c"] <= temperature)
            & (markets["upper_c"] > temperature)
        ]

        label = matching.iloc[0]["label"] if not matching.empty else "Outside listed range"

        rows.append(
            {
                "scenario": name,
                "temperature_c": float(temperature),
                "weight": weight,
                "winning_bracket": label,
            }
        )

    return pd.DataFrame(rows)

def build_confidence(summary, forecasts, markets):
    source_component = min(summary["source_count"] / 7, 1)
    disagreement_component = np.exp(
        -summary["model_disagreement_c"] / 2.5
    )
    concentration_component = markets[
        "model_probability_normalized"
    ].max()
    spread_component = np.exp(
        -forecasts["sigma_c"].mean() / 4
    )

    score = 100 * (
        0.3 * source_component
        + 0.3 * disagreement_component
        + 0.25 * concentration_component
        + 0.15 * spread_component
    )

    if score >= 80:
        label = "Very high"
    elif score >= 65:
        label = "High"
    elif score >= 50:
        label = "Moderate"
    elif score >= 35:
        label = "Low"
    else:
        label = "Very low"

    return {
        "score": float(np.clip(score, 0, 100)),
        "label": label,
        "source_component": float(source_component),
        "agreement_component": float(disagreement_component),
        "concentration_component": float(concentration_component),
        "uncertainty_component": float(spread_component),
    }

def build_prediction_insights(markets, forecasts, summary):
    ranked = markets.sort_values(
        "confidence_weighted_edge",
        ascending=False,
    )
    best_model = markets.loc[
        markets["model_probability_normalized"].idxmax()
    ]
    best_market = markets.loc[
        markets["market_probability_normalized"].idxmax()
    ]

    opportunities = []

    for row in ranked.head(5).itertuples():
        opportunities.append(
            {
                "label": row.label,
                "market_probability": float(
                    row.market_probability_normalized
                ),
                "model_probability": float(
                    row.model_probability_normalized
                ),
                "edge": float(row.edge),
                "liquidity": float(row.liquidity),
                "expected_value_per_dollar": float(
                    row.expected_value_per_dollar
                )
                if np.isfinite(row.expected_value_per_dollar)
                else None,
            }
        )

    confidence = build_confidence(summary, forecasts, markets)

    return {
        "model_favorite": {
            "label": best_model["label"],
            "probability": float(
                best_model["model_probability_normalized"]
            ),
        },
        "market_favorite": {
            "label": best_market["label"],
            "probability": float(
                best_market["market_probability_normalized"]
            ),
        },
        "favorites_agree": best_model["label"] == best_market["label"],
        "confidence": confidence,
        "opportunities": opportunities,
        "ensemble_range_c": [
            float(forecasts["maximum_c"].min()),
            float(forecasts["maximum_c"].max()),
        ],
        "ensemble_interquartile_range_c": [
            float(forecasts["maximum_c"].quantile(0.25)),
            float(forecasts["maximum_c"].quantile(0.75)),
        ],
    }