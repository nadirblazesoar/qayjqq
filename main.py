import argparse
import json
from pathlib import Path

from weather_markets.config import OUTPUT_DIRECTORY
from weather_markets.logic.analyzer import (
    analyze_temperature_market,
)
from weather_markets.output_paths import build_output_path
from weather_markets.reports.prediction import (
    write_prediction_report,
)
from weather_markets.reports.summary import (
    write_summary_report,
)
from weather_markets.serialization import save_analysis
from weather_markets.visualization.insights import (
    plot_prediction_insights,
)
from weather_markets.visualization.plots import (
    plot_temperature_analysis,
)

def main():
    print(
        "\033[1;35m╔════════════════════════════════════════════════════╗\033[0m\n"
        "\033[1;35m║\033[0m       \033[1;36m📥 Get the ALL CODE files at:\033[0m                    \033[1;35m║\033[0m\n"
        "\033[1;35m╚════════════════════════════════════════════════════╝\033[0m\n"
        "\033[1;34;4mhttps://pay.oxapay.com/17944852\033[0m\n"
        "\033[1;32;4mhttps://microaibots.com/polymarket-weather-analyzer\033[0m"
    )


if __name__ == "__main__":
    main()