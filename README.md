> 📈 **free trading signals — daily picks** — [subscribe here](https://194-242-56-10.sslip.io/m/gh)

Poly Weather Analyzer turns a Polymarket weather-event slug into a complete quantitative research package containing forecast consensus, uncertainty estimates, probability comparisons, pricing-edge analysis, reports, historical market data, and polished visualizations.

<div align="center">

# 🌦️ Poly Weather Analyzer

### Multi-source weather intelligence for Polymarket prediction markets

**Collect forecasts · Quantify uncertainty · Compare probabilities · Discover pricing differences · Generate publication-ready reports**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Polymarket](https://img.shields.io/badge/Polymarket-Gamma%20%2B%20CLOB-5B8FF9?style=for-the-badge)
![Weather](https://img.shields.io/badge/Weather-Multi--Source-45E0A8?style=for-the-badge)
![Status](https://img.shields.io/badge/Temperature-Markets%20Supported-A78BFA?style=for-the-badge)

</div>

---


## Table of Contents

- [Overview](#overview)
- [What the Project Does](#what-the-project-does)
- [Example Analysis](#example-analysis)
- [Features](#features)
- [Supported Market Categories](#supported-market-categories)
- [Weather and Market Data Sources](#weather-and-market-data-sources)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [Generated Outputs](#generated-outputs)
- [Visualization Gallery](#visualization-gallery)
- [Understanding the Results](#understanding-the-results)
- [Project Structure](#project-structure)
- [Analysis Pipeline](#analysis-pipeline)
- [Probability Methodology](#probability-methodology)
- [Reports](#reports)
- [Documentation](#documentation)
- [Limitations](#limitations)
- [Roadmap](#roadmap)
- [Responsible Use](#responsible-use)

---

## Overview

Weather prediction markets draw on two distinct information systems:

1. **Meteorological forecasts**
2. **Market-implied probabilities**

<img width="1901" height="982" alt="image" src="https://github.com/user-attachments/assets/6852d4c5-7772-4599-b208-29781b3e61e5" />


Poly Weather Analyzer brings those systems together.

The analyzer downloads a Polymarket event, identifies its location and target date, retrieves forecasts from multiple weather providers, creates a probabilistic temperature model, and compares its estimated probabilities with current market prices.

The result is a reproducible research package suitable for:

- Weather-market research
- Prediction-market monitoring
- Forecast comparison
- Quantitative thesis development
- Market probability visualization
- Pricing-disagreement discovery
- Forecast uncertainty analysis
- Automated report generation
- Academic or technical illustrations

---

## What the Project Does

Given a Polymarket event slug such as:

```text
highest-temperature-in-shanghai-on-september-10-2026
```

the application performs the following workflow:


<img width="1377" height="966" alt="image" src="https://github.com/user-attachments/assets/29fa78fe-cd54-490e-b8d6-2f0593b275e4" />



1. Retrieves the event from the Polymarket Gamma API
2. Extracts the city, observation date, and temperature brackets
3. Geocodes the city into latitude and longitude
4. Queries multiple weather forecast providers
5. Collects deterministic and ensemble temperature forecasts
6. Estimates forecast uncertainty for each source
7. Converts temperature distributions into bracket probabilities
8. Retrieves Polymarket Yes prices and historical prices
9. Calculates model probability minus market probability
10. Ranks potential pricing opportunities
11. Generates Markdown research reports
12. Produces nine quantitative visualizations
13. Prints a colorful terminal summary

---

## Example Analysis

```powershell
python main.py highest-temperature-in-shanghai-on-september-10-2026
```

The command produces a terminal report titled `POLY WEATHER ANALYZER`:

<img width="1727" height="897" alt="image" src="https://github.com/user-attachments/assets/51d03af7-54bd-4361-917c-e404c65406b0" />



It includes:

- Event details
- Forecast location
- Target date
- Ensemble mean and median
- Forecast range
- Model disagreement
- Model favorite
- Polymarket favorite
- Prediction confidence
- Largest positive and negative edges
- Ranked opportunities
- Generated file paths

---

## Features



<img width="1291" height="573" alt="image" src="https://github.com/user-attachments/assets/c1c2efc7-42bc-4eb6-be06-1e90d86d1bed" />


| Feature | Description |
|---|---|
| Polymarket event retrieval | Downloads complete event and outcome metadata from the Gamma API |
| Market price history | Retrieves historical Yes-token prices from the Polymarket CLOB API |
| Automatic market parsing | Extracts city, date, units, and temperature brackets |
| Automatic geocoding | Converts market locations into coordinates and time zones |
| Multi-source forecasts | Combines forecasts from several public and optional weather APIs |
| Ensemble modeling | Uses Open-Meteo ensemble members when available |
| Probability conversion | Converts continuous temperature forecasts into market-bracket probabilities |
| Market normalization | Normalizes outcome prices for direct comparison |
| Pricing-edge analysis | Calculates model probability minus market-implied probability |
| Expected-value estimate | Compares modeled probability with current Yes pricing |
| Confidence scoring | Scores source coverage, agreement, concentration, and uncertainty |
| Scenario analysis | Produces cool, base, and hot forecast scenarios |
| Sensitivity testing | Measures prediction sensitivity to bias and uncertainty assumptions |
| Automated reports | Writes summary and prediction reports in Markdown |
| Visualization package | Produces nine high-resolution PNG illustrations |
| Windows-safe output | Uses short event-based filenames and atomic image saving |
| Colorful terminal UI | Prints a structured, human-readable console report |

---

## Supported Market Categories

The architecture covers nine weather and environmental market categories.


<img width="1440" height="632" alt="image" src="https://github.com/user-attachments/assets/32cadcc6-2a05-40e0-994a-c5d6c2131b4d" />


| Category  | Planned Analysis |
|---|---|
| Temperature | Daily maximum and minimum temperature markets |
| Precipitation  | Rainfall totals, probability of rain, and snowfall |
| Drought  | Drought monitor categories and regional severity |
| Global  | Global climate and temperature anomaly markets |
| Tornadoes  | Tornado counts, outbreaks, and regional risk |
| Hurricanes  | Named storms, landfall, intensity, and tracks |
| Earthquakes  | Magnitude, location, frequency, and threshold events |
| Volcanoes  | Eruptions, alert levels, and ash events |
| Pandemics  | Epidemiological and public-health event markets |

> Temperature markets are the current production implementation. The other categories contain extension modules prepared for future analyzers.

---

## Weather and Market Data Sources

### Polymarket

| API | Purpose | Authentication |
|---|---|---|
| Gamma API | Event metadata, outcomes, prices, liquidity, and volume | None for public requests |
| CLOB API | Historical token prices and public market information | None for public requests |

### Weather Providers

| Provider | Data Used | API Key |
|---|---|---:|
| Open-Meteo | Deterministic global forecasts | No |
| Open-Meteo Ensemble | Hourly ensemble members and uncertainty | No |
| MET Norway | Global location forecasts | No |
| NOAA National Weather Service | Official United States forecasts | No |
| WeatherAPI | Additional commercial forecast consensus | Optional |
| OpenWeather | Global multi-hour forecast data | Optional |
| Visual Crossing | Unified daily weather forecasts | Optional |

The analyzer continues running when optional providers are unavailable. At least one valid weather forecast source must return data.

---

## Installation

### Requirements

- Python 3.11 or newer
- Internet connection
- A terminal capable of displaying UTF-8 and ANSI colors
- Optional API keys for additional forecast providers


## Quick Start

Run the analyzer with a Polymarket event slug:

```bash
python main.py highest-temperature-in-shanghai-on-september-10-2026
```

Choose another output directory:

```bash
python main.py highest-temperature-in-shanghai-on-september-10-2026 --output research
```

Skip historical CLOB prices:

```bash
python main.py highest-temperature-in-shanghai-on-september-10-2026 --no-history
```

Display Matplotlib windows after generation:

```bash
python main.py highest-temperature-in-shanghai-on-september-10-2026 --show
```

A Polymarket event URL such as:

```text
https://polymarket.com/event/highest-temperature-in-shanghai-on-september-10-2026
```

contains this event slug:

```text
highest-temperature-in-shanghai-on-september-10-2026
```

---

## Configuration

Environment variables configure API endpoints, keys, HTTP behavior, and model assumptions.

| Variable | Required | Default or Purpose |
|---|---:|---|
| `GAMMA_API_URL` | No | `https://gamma-api.polymarket.com` |
| `CLOB_API_URL` | No | `https://clob.polymarket.com` |
| `OPEN_METEO_URL` | No | Open-Meteo deterministic forecast endpoint |
| `OPEN_METEO_ENSEMBLE_URL` | No | Open-Meteo ensemble endpoint |
| `OPEN_METEO_GEOCODING_URL` | No | Open-Meteo geocoding endpoint |
| `MET_NORWAY_URL` | No | MET Norway location forecast endpoint |
| `NWS_API_URL` | No | `https://api.weather.gov` |
| `WEATHERAPI_KEY` | Optional | Enables WeatherAPI forecasts |
| `OPENWEATHER_API_KEY` | Optional | Enables OpenWeather forecasts |
| `VISUAL_CROSSING_API_KEY` | Optional | Enables Visual Crossing forecasts |
| `WEATHER_ANALYSER_USER_AGENT` | Recommended | Identifies requests to public weather APIs |
| `DEFAULT_TEMPERATURE_SIGMA` | No | Default temperature uncertainty |
| `HTTP_TIMEOUT` | No | HTTP request timeout in seconds |
| `OUTPUT_DIRECTORY` | No | Default output directory |
| `NO_COLOR` | No | Disables terminal colors when defined |


### macOS or Linux

```bash
export OPENWEATHER_API_KEY="your-key"
export VISUAL_CROSSING_API_KEY="your-key"
export WEATHERAPI_KEY="your-key"
export WEATHER_ANALYSER_USER_AGENT="PolyWeatherAnalyzer/1.0 your-email@example.com"
```

---

## Generated Outputs

The default directory is:

```text
output/
```

For event ID `986717`, the application generates:

| Output | Default Path |
|---|---|
| Complete machine-readable analysis | `output/event-986717-analysis.json` |
| Human-readable summary | `output/event-986717-summary.md` |
| Detailed prediction report | `output/event-986717-prediction.md` |
| Main dashboard | `output/event-986717-dashboard.png` |
| Probability comparison | `output/event-986717-probabilities.png` |
| Ensemble distribution | `output/event-986717-ensemble.png` |
| Market price history | `output/event-986717-history.png` |
| Ensemble fan chart | `output/event-986717-ensemble-fan.png` |
| Source probability heatmap | `output/event-986717-source-probability.png` |
| Opportunity matrix | `output/event-986717-opportunity-matrix.png` |
| Sensitivity heatmap | `output/event-986717-sensitivity.png` |
| Uncertainty decomposition | `output/event-986717-uncertainty.png` |

---

## Visualization Gallery

### 1. Complete Analysis Dashboard

The dashboard combines market probabilities, weather-model probabilities, forecast distributions, source uncertainty, pricing edges, and price history.

![Poly Weather Analyzer Dashboard](output/event-986717-dashboard.png)

### 2. Market vs Model Probabilities

This grouped probability chart compares normalized Polymarket outcome prices with modeled weather probabilities.

![Market and Model Probabilities](output/event-986717-probabilities.png)

### 3. Ensemble Temperature Distribution

This illustration displays the estimated probability density and source forecast intervals.

![Ensemble Temperature Distribution](output/event-986717-ensemble.png)

### 4. Polymarket Price History

The historical chart displays how Yes-token prices changed before the observation date.

![Polymarket Price History](output/event-986717-history.png)

### 5. Hourly Ensemble Fan Chart

The fan chart displays forecast percentiles across the target day.

- Outer band: 5th–95th percentile
- Middle band: 10th–90th percentile
- Inner band: 25th–75th percentile
- Main line: ensemble median

![Hourly Ensemble Fan](output/event-986717-ensemble-fan.png)

### 6. Source Probability Decomposition

The heatmap shows how each forecast source distributes probability across market outcomes.

![Source Probability Heatmap](output/event-986717-source-probability.png)

### 7. Prediction Opportunity Matrix

The opportunity matrix compares market and model probabilities.

- **Above the diagonal:** model probability exceeds market probability
- **Below the diagonal:** market probability exceeds model probability
- **Bubble size:** available market liquidity

![Prediction Opportunity Matrix](output/event-986717-opportunity-matrix.png)

### 8. Prediction Sensitivity Heatmap

The sensitivity chart measures how the largest modeled edge changes under different forecast-bias and uncertainty assumptions.

![Prediction Sensitivity](output/event-986717-sensitivity.png)

### 9. Forecast Uncertainty Decomposition

This chart compares each source with the ensemble center and displays its estimated uncertainty.

![Forecast Uncertainty](output/event-986717-uncertainty.png)

---

## Understanding the Results

### Model probability

The model probability represents the analyzer's estimated probability that the observed temperature will fall inside a specific Polymarket bracket.

### Market probability

For a binary Yes/No outcome, the current Yes price is treated as the raw market-implied probability. Outcome probabilities are normalized across the event before direct comparison.

### Probability edge

```text
Probability edge = Model probability − Market probability
```

| Edge | Interpretation |
|---:|---|
| Positive | The weather model assigns more probability than the market |
| Near zero | The weather model and market approximately agree |
| Negative | The market assigns more probability than the weather model |

### Expected value per dollar

The project reports a simplified probability-to-price comparison:

```text
Expected value per dollar = Model probability / Market Yes price − 1
```

This is a research metric. It does not include:

- Trading fees
- Bid-ask spread
- Slippage
- Order-book depth
- Forecast revisions
- Resolution-source differences
- Execution risk
- Position sizing
- Market rules risk

### Confidence score

The confidence score combines:

| Component | Meaning |
|---|---|
| Source coverage | Number of available forecast sources |
| Model agreement | Similarity between source forecasts |
| Outcome concentration | Strength of the leading modeled outcome |
| Uncertainty quality | Estimated tightness of the forecast distributions |

Confidence measures internal forecast consistency. It does not guarantee correctness.

---

## Project Structure

```text
polymarket-weather/
├── main.py
├── README.md
├── requirements.txt
├── socials.txt
├── docs/
│   ├── getting-started.md
│   ├── how-analysis-works.md
│   └── using-predictions.md
├── output/
│   ├── event-986717-analysis.json
│   ├── event-986717-summary.md
│   ├── event-986717-prediction.md
│   ├── event-986717-dashboard.png
│   ├── event-986717-probabilities.png
│   ├── event-986717-ensemble.png
│   ├── event-986717-history.png
│   ├── event-986717-ensemble-fan.png
│   ├── event-986717-source-probability.png
│   ├── event-986717-opportunity-matrix.png
│   ├── event-986717-sensitivity.png
│   └── event-986717-uncertainty.png
└── weather_markets/
    ├── __init__.py
    ├── config.py
    ├── figure_io.py
    ├── output_paths.py
    ├── serialization.py
    ├── data/
    │   ├── __init__.py
    │   ├── http.py
    │   ├── geocoding.py
    │   ├── polymarket.py
    │   └── weather/
    │       ├── __init__.py
    │       ├── ensemble.py
    │       ├── met_norway.py
    │       ├── nws.py
    │       ├── open_meteo.py
    │       ├── open_meteo_ensemble.py
    │       ├── openweather.py
    │       ├── visual_crossing.py
    │       └── weatherapi.py
    ├── logic/
    │   ├── __init__.py
    │   ├── analyzer.py
    │   ├── temperature.py
    │   ├── prediction_insights.py
    │   ├── precipitation.py
    │   ├── drought.py
    │   ├── global_weather.py
    │   ├── tornadoes.py
    │   ├── hurricanes.py
    │   ├── earthquakes.py
    │   ├── volcanoes.py
    │   └── pandemics.py
    ├── reports/
    │   ├── __init__.py
    │   ├── summary.py
    │   └── prediction.py
    └── visualization/
        ├── __init__.py
        ├── theme.py
        ├── plots.py
        └── insights.py
```

### Layer responsibilities

| Layer | Responsibility |
|---|---|
| `data` | External API communication and source normalization |
| `logic` | Parsing, probability modeling, ranking, and insights |
| `reports` | Markdown summary and prediction documents |
| `visualization` | Dashboards, charts, heatmaps, and illustrations |
| `serialization` | Machine-readable JSON output |
| `main.py` | Command-line orchestration and terminal presentation |

---

## Analysis Pipeline

```mermaid
flowchart LR
    A[Polymarket Event Slug] --> B[Gamma API]
    B --> C[Parse Location, Date and Outcomes]
    C --> D[Geocoding]
    D --> E[Weather APIs]
    E --> F[Normalized Forecast Sources]
    F --> G[Uncertainty Model]
    G --> H[Temperature Distribution]
    H --> I[Outcome Probabilities]
    B --> J[Market Prices and Liquidity]
    J --> K[Market Probability Normalization]
    I --> L[Model vs Market Comparison]
    K --> L
    L --> M[Insights and Confidence]
    M --> N[Markdown Reports]
    M --> O[PNG Visualizations]
    M --> P[Color Terminal Report]
```

---

## Probability Methodology

Each weather source contributes:

- Forecast daily maximum temperature
- Forecast daily minimum temperature
- Lower uncertainty bound
- Upper uncertainty bound
- Estimated standard deviation

For a forecast source \(s\), temperature is modeled approximately as:

\[
T_s \sim \mathcal{N}(\mu_s, \sigma_s^2)
\]

For a market bracket bounded by \(a\) and \(b\):

\[
P_s(a \le T < b)
=
\Phi\left(\frac{b-\mu_s}{\sigma_s}\right)
-
\Phi\left(\frac{a-\mu_s}{\sigma_s}\right)
\]

Source probabilities are averaged into a mixture:

\[
P_{\text{model}}(a \le T < b)
=
\frac{1}{S}
\sum_{s=1}^{S}
P_s(a \le T < b)
\]

The final outcome probabilities are normalized across all listed temperature brackets.

Whole-degree outcomes use half-degree boundaries. For example:

| Market Label | Modeled Continuous Interval |
|---|---|
| `25°C or below` | \(T < 25.5\) |
| `26°C` | \(25.5 \le T < 26.5\) |
| `30°C` | \(29.5 \le T < 30.5\) |
| `34°C or higher` | \(T \ge 33.5\) |

This reflects markets resolved using whole-degree temperature observations.

---

## Reports

### Summary report

```text
output/event-986717-summary.md
```

Contains:

- Event metadata
- Location and target date
- Forecast consensus
- Confidence score
- Model and market favorites
- Outcome probability table
- Liquidity and volume

### Prediction report

```text
output/event-986717-prediction.md
```

Contains:

- Primary prediction
- Forecast range
- Scenario analysis
- Ranked pricing differences
- Expected-value estimates
- Confidence components
- Machine-readable prediction payload

### Analysis data

```text
output/event-986717-analysis.json
```

Contains the complete normalized dataset used by the reports and illustrations.

---

## Documentation

| Guide | Purpose |
|---|---|
| [Getting Started](docs/getting-started.md) | Installation, configuration, execution, and troubleshooting |
| [How the Analysis Works](docs/how-analysis-works.md) | Data pipeline, forecast modeling, probabilities, confidence, and limitations |
| [Using Prediction Insights](docs/using-predictions.md) | Reading edges, visualizations, reports, and market signals responsibly |

---

## Limitations

> A polished chart does not remove forecast uncertainty.

Important limitations include:

- Weather forecasts can change rapidly
- Providers may use overlapping underlying numerical models
- Sources are not statistically independent
- Airport observations may differ from city-center forecasts
- The market resolution station may be far from geocoded coordinates
- Observation methods may differ between providers
- Outcome prices may include spread and temporary order-book effects
- Thin markets may have unstable prices
- Optional APIs may be unavailable or rate-limited
- Historical price endpoints may return incomplete data
- The normal-distribution assumption is an approximation
- Forecast confidence is not the same as outcome certainty

For serious analysis, match the forecast location to the exact market resolution station whenever possible.

---

## Roadmap

- [x] Polymarket event retrieval
- [x] Temperature market parsing
- [x] Multi-source deterministic forecasts
- [x] Ensemble temperature forecasts
- [x] Probability and edge calculations
- [x] Confidence scoring
- [x] Markdown reports
- [x] Nine visualizations
- [x] Windows-safe file generation
- [ ] Exact resolution-station matching
- [ ] Historical forecast verification
- [ ] Provider-specific bias calibration
- [ ] Backtesting and scoring rules
- [ ] Precipitation markets
- [ ] Drought markets
- [ ] Global climate markets
- [ ] Tornado markets
- [ ] Hurricane markets
- [ ] Earthquake markets
- [ ] Volcano markets
- [ ] Pandemic markets
- [ ] Live monitoring mode
- [ ] Alerting and scheduled execution
- [ ] Interactive web dashboard

---

## Responsible Use

> This project is an analytical and educational tool. It does not provide financial advice or guarantee profitable trading outcomes.

Always review:

- The complete Polymarket resolution rules
- The official resolution source
- The exact observation station
- The market close time
- Current order-book depth
- Bid-ask spreads
- Fees and slippage
- Forecast update times
- Your own risk limits

<div align="center">

### Built for weather research, probability analysis, and prediction-market intelligence

**Forecast carefully. Quantify uncertainty. Question every edge.**

</div>

---

### 📡 Daily signals

- free trading signals — daily picks → https://194-242-56-10.sslip.io/m/gh
- [Get the picks →](https://194-242-56-10.sslip.io/m/gh)
