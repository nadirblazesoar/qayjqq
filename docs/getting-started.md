# Getting Started with Poly Weather Analyzer

> This guide explains how to install, configure, run, and troubleshoot Poly Weather Analyzer.

## Contents

- [What You Need](#what-you-need)
- [Installation](#installation)
- [Virtual Environment](#virtual-environment)
- [Installing Dependencies](#installing-dependencies)
- [Finding an Event Slug](#finding-an-event-slug)
- [Running an Analysis](#running-an-analysis)
- [Command-Line Options](#command-line-options)
- [Optional API Keys](#optional-api-keys)
- [Understanding the Output Directory](#understanding-the-output-directory)
- [Opening the Results](#opening-the-results)
- [Troubleshooting](#troubleshooting)
- [Recommended Workflow](#recommended-workflow)

---

## What You Need

Before running the project, make sure you have:

| Requirement | Recommendation |
|---|---|
| Python | Python 3.11 or newer |
| Internet | Required for Polymarket and weather APIs |
| Terminal | PowerShell, Windows Terminal, Bash, or another UTF-8 terminal |
| Disk space | Enough space for reports and high-resolution PNG files |
| API keys | Optional for OpenWeather, Visual Crossing, and WeatherAPI |

The core analysis can use providers that do not require API keys.

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd polymarket-weather
```

If the project was downloaded as a ZIP file:

1. Extract the ZIP
2. Open a terminal
3. Change into the extracted directory

Windows example:

```powershell
cd C:\Users\YourName\Desktop\polymarket-weather
```

macOS or Linux example:

```bash
cd ~/Desktop/polymarket-weather
```

---

## Virtual Environment

A virtual environment keeps project packages separate from global Python packages.

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell prevents activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### Windows Command Prompt

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

After activation, the terminal usually displays:

```text
(.venv)
```

---

## Installing Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

The primary packages include:

| Package | Purpose |
|---|---|
| `httpx` | HTTP requests to external APIs |
| `numpy` | Numerical calculations |
| `pandas` | Tabular data processing |
| `scipy` | Probability distributions |
| `matplotlib` | Chart generation |
| `seaborn` | Heatmaps and visual styling |

Verify the installation:

```bash
python -c "import httpx, numpy, pandas, scipy, matplotlib, seaborn; print('Dependencies ready')"
```

---

## Finding an Event Slug

A Polymarket event URL may look like:

```text
https://polymarket.com/event/highest-temperature-in-shanghai-on-september-10-2026
```

The slug is everything after `/event/`:

```text
highest-temperature-in-shanghai-on-september-10-2026
```

Use the slug as the first command-line argument.

---

## Running an Analysis

```bash
python main.py highest-temperature-in-shanghai-on-september-10-2026
```

The analyzer will:

1. Download the event
2. Parse its location and date
3. Query weather providers
4. Retrieve market price history
5. Build a forecast distribution
6. Calculate outcome probabilities
7. Rank model-market disagreements
8. Generate reports
9. Generate visualizations
10. Print a terminal summary

The default output directory is:

```text
output/
```

---

## Command-Line Options

### Basic syntax

```text
python main.py EVENT_SLUG [OPTIONS]
```

### Available options

| Option | Purpose |
|---|---|
| `EVENT_SLUG` | Required Polymarket event slug |
| `--output PATH` | Changes the output directory |
| `--no-history` | Skips historical CLOB price retrieval |
| `--show` | Opens Matplotlib chart windows |
| `--help` | Displays command help |

### Use a custom output directory

```bash
python main.py highest-temperature-in-shanghai-on-september-10-2026 --output research
```

### Skip historical prices

```bash
python main.py highest-temperature-in-shanghai-on-september-10-2026 --no-history
```

This can reduce API requests and execution time.

### Display generated charts

```bash
python main.py highest-temperature-in-shanghai-on-september-10-2026 --show
```

---

## Optional API Keys

The application works with public providers, but optional API keys can increase forecast-source coverage.

### Windows PowerShell

```powershell
$env:OPENWEATHER_API_KEY="your-openweather-key"
$env:VISUAL_CROSSING_API_KEY="your-visual-crossing-key"
$env:WEATHERAPI_KEY="your-weatherapi-key"
```

### macOS or Linux

```bash
export OPENWEATHER_API_KEY="your-openweather-key"
export VISUAL_CROSSING_API_KEY="your-visual-crossing-key"
export WEATHERAPI_KEY="your-weatherapi-key"
```

### Recommended user agent

Some public weather APIs request an identifiable user agent.

Windows PowerShell:

```powershell
$env:WEATHER_ANALYSER_USER_AGENT="PolyWeatherAnalyzer/1.0 your-email@example.com"
```

macOS or Linux:

```bash
export WEATHER_ANALYSER_USER_AGENT="PolyWeatherAnalyzer/1.0 your-email@example.com"
```

### Persistent Windows configuration

```powershell
setx OPENWEATHER_API_KEY "your-openweather-key"
setx VISUAL_CROSSING_API_KEY "your-visual-crossing-key"
setx WEATHERAPI_KEY "your-weatherapi-key"
```

Open a new terminal after using `setx`.

---

## Understanding the Output Directory

For event ID `986717`, the output directory contains:

```text
output/
├── event-986717-analysis.json
├── event-986717-summary.md
├── event-986717-prediction.md
├── event-986717-dashboard.png
├── event-986717-probabilities.png
├── event-986717-ensemble.png
├── event-986717-history.png
├── event-986717-ensemble-fan.png
├── event-986717-source-probability.png
├── event-986717-opportunity-matrix.png
├── event-986717-sensitivity.png
└── event-986717-uncertainty.png
```

Short event-based filenames are used to avoid Windows path-length and invalid-filename problems.

---

## Opening the Results

### Windows PowerShell

Open the output directory:

```powershell
explorer output
```

Open the dashboard:

```powershell
start output\event-986717-dashboard.png
```

Open the summary report:

```powershell
start output\event-986717-summary.md
```

### macOS

```bash
open output
open output/event-986717-dashboard.png
```

### Linux

```bash
xdg-open output
xdg-open output/event-986717-dashboard.png
```

---

## Troubleshooting

### No weather forecasts available

Possible causes:

- The event date is outside provider forecast horizons
- A provider is temporarily unavailable
- The location was geocoded incorrectly
- Network access is blocked
- Optional API keys are missing
- The target date is too far in the past or future

Try:

```bash
python main.py EVENT_SLUG --no-history
```

Then verify that Open-Meteo is reachable from your browser or network.

### Location not found

The analyzer extracts the location from the event title or series title. Unusual titles may not match the parser.

Verify:

- The event is a temperature market
- The title contains a recognizable city
- The Gamma API response includes the expected title and series

### Invalid output path on Windows

The project uses short event-based filenames and atomic PNG saving.

Use a short output directory if the problem continues:

```powershell
python main.py EVENT_SLUG --output C:\poly-output
```

### Terminal colors do not display correctly

Use Windows Terminal or a modern PowerShell terminal.

Disable colors when redirecting output:

```powershell
$env:NO_COLOR="1"
python main.py EVENT_SLUG
```

### Historical market prices are missing

The CLOB history endpoint may return no data for:

- New markets
- Inactive tokens
- Markets without trade history
- Temporarily unavailable endpoints

The analyzer falls back to a current-price and liquidity visualization.

### Optional provider is not appearing

Confirm that its API key is available:

Windows PowerShell:

```powershell
echo $env:OPENWEATHER_API_KEY
echo $env:VISUAL_CROSSING_API_KEY
echo $env:WEATHERAPI_KEY
```

macOS or Linux:

```bash
echo "$OPENWEATHER_API_KEY"
echo "$VISUAL_CROSSING_API_KEY"
echo "$WEATHERAPI_KEY"
```

### Matplotlib cannot generate images

Reinstall Pillow and Matplotlib:

```bash
pip install --upgrade --force-reinstall pillow matplotlib
```

Use a non-synchronized short directory if OneDrive causes file-locking problems:

```powershell
python main.py EVENT_SLUG --output C:\poly-output
```

---

## Recommended Workflow

1. Find a supported temperature market
2. Read its complete resolution rules
3. Identify the exact observation station
4. Run the analyzer
5. Review the forecast-source table
6. Check whether providers agree
7. Compare model and market favorites
8. Inspect the sensitivity heatmap
9. Review liquidity and price history
10. Re-run after major forecast updates
11. Record how the prediction changes over time

> The most useful analysis is not a single run. It is a sequence of runs showing how weather forecasts and market prices react to new information.