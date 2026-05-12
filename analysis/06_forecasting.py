"""Forecast daily bakery demand with moving average methods."""

from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"
CLEANED_FILE = DATA_DIR / "bakery_sales_cleaned.csv"
CHART_DPI = 300


def add_moving_average_forecast(forecast, window):
    forecast[f"forecast_{window}_day_ma"] = (
        forecast["actual_daily_demand"].rolling(window=window, min_periods=window).mean().shift(1)
    )
    forecast[f"forecast_error_{window}_day"] = (
        forecast["actual_daily_demand"] - forecast[f"forecast_{window}_day_ma"]
    )
    forecast[f"absolute_error_{window}_day"] = forecast[f"forecast_error_{window}_day"].abs()
    forecast[f"absolute_percentage_error_{window}_day"] = (
        forecast[f"absolute_error_{window}_day"] / forecast["actual_daily_demand"] * 100
    )
    return forecast


def forecast_metrics(forecast, window):
    valid = forecast.dropna(subset=[f"forecast_{window}_day_ma"]).copy()
    return {
        "mae": round(valid[f"absolute_error_{window}_day"].mean(), 2) if not valid.empty else None,
        "mape": round(valid[f"absolute_percentage_error_{window}_day"].mean(), 2) if not valid.empty else None,
        "evaluated_days": len(valid),
    }


def plot_forecast(forecast, forecast_column, filename, title, label):
    fig, ax = plt.subplots(figsize=(12, 5.5))
    ax.plot(forecast["date"], forecast["actual_daily_demand"], linewidth=1.8, label="Actual Daily Demand")
    ax.plot(forecast["date"], forecast[forecast_column], linewidth=1.8, label=label)
    ax.set_title(title)
    ax.set_xlabel("Sales Date")
    ax.set_ylabel("Item Records Sold")
    ax.grid(axis="y", alpha=0.25)
    ax.legend()
    ax.xaxis.set_major_locator(mdates.AutoDateLocator(minticks=6, maxticks=10))
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(ax.xaxis.get_major_locator()))
    fig.tight_layout()
    fig.savefig(CHART_DIR / filename, dpi=CHART_DPI)
    plt.close(fig)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(CLEANED_FILE, parse_dates=["date"])

    forecast = df.groupby("date").size().reset_index(name="actual_daily_demand")
    forecast = forecast.sort_values("date").reset_index(drop=True)
    forecast = add_moving_average_forecast(forecast, 3)

    if len(forecast) >= 8:
        forecast = add_moving_average_forecast(forecast, 7)
    else:
        forecast["forecast_7_day_ma"] = pd.NA
        forecast["forecast_error_7_day"] = pd.NA
        forecast["absolute_error_7_day"] = pd.NA
        forecast["absolute_percentage_error_7_day"] = pd.NA

    numeric_columns = [column for column in forecast.columns if column != "date"]
    forecast[numeric_columns] = forecast[numeric_columns].round(2)
    forecast.to_csv(OUTPUT_DIR / "forecast_results.csv", index=False)

    metrics_3 = forecast_metrics(forecast, 3)
    metrics_7 = forecast_metrics(forecast, 7)

    if metrics_7["mape"] is None:
        better_method = "3-day moving average"
    elif metrics_3["mape"] <= metrics_7["mape"]:
        better_method = "3-day moving average"
    else:
        better_method = "7-day moving average"

    accuracy_summary = pd.DataFrame(
        [
            {
                "mae_3_day_moving_average": metrics_3["mae"],
                "mape_3_day_moving_average": metrics_3["mape"],
                "evaluated_days_3_day": metrics_3["evaluated_days"],
                "mae_7_day_moving_average": metrics_7["mae"],
                "mape_7_day_moving_average": metrics_7["mape"],
                "evaluated_days_7_day": metrics_7["evaluated_days"],
                "better_method": better_method,
                "smoother_method": "7-day moving average",
            }
        ]
    )
    accuracy_summary.to_csv(OUTPUT_DIR / "forecast_accuracy_summary.csv", index=False)

    plot_forecast(
        forecast,
        "forecast_3_day_ma",
        "daily_forecast_3_day_ma.png",
        "Actual Demand vs 3-Day Moving Average Forecast",
        "3-Day Moving Average",
    )
    plot_forecast(
        forecast,
        "forecast_3_day_ma",
        "daily_forecast.png",
        "Actual Demand vs 3-Day Moving Average Forecast",
        "3-Day Moving Average",
    )
    plot_forecast(
        forecast,
        "forecast_7_day_ma",
        "daily_forecast_7_day_ma.png",
        "Actual Demand vs 7-Day Moving Average Forecast",
        "7-Day Moving Average",
    )

    fig, ax = plt.subplots(figsize=(12, 5.5))
    ax.plot(forecast["date"], forecast["actual_daily_demand"], linewidth=1.7, label="Actual Daily Demand")
    ax.plot(forecast["date"], forecast["forecast_3_day_ma"], linewidth=1.7, label="3-Day Moving Average")
    ax.plot(forecast["date"], forecast["forecast_7_day_ma"], linewidth=1.7, label="7-Day Moving Average")
    ax.set_title("Forecast Comparison")
    ax.set_xlabel("Sales Date")
    ax.set_ylabel("Item Records Sold")
    ax.grid(axis="y", alpha=0.25)
    ax.legend()
    ax.xaxis.set_major_locator(mdates.AutoDateLocator(minticks=6, maxticks=10))
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(ax.xaxis.get_major_locator()))
    fig.tight_layout()
    fig.savefig(CHART_DIR / "forecast_comparison.png", dpi=CHART_DPI)
    plt.close(fig)

    print("Forecast results, accuracy summary, and moving average charts created.")


if __name__ == "__main__":
    main()
