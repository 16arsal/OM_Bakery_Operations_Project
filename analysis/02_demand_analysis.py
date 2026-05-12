"""Create demand summaries and demand charts from the cleaned bakery dataset."""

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

PERIOD_ORDER = [
    "Early Morning",
    "Morning Peak",
    "Midday",
    "Lunch Peak",
    "Afternoon",
    "Evening",
    "Night",
]


def save_chart(path):
    plt.tight_layout()
    plt.savefig(path, dpi=CHART_DPI)
    plt.close()


def demand_variability_label(coefficient_of_variation):
    if coefficient_of_variation < 0.20:
        return "Stable"
    if coefficient_of_variation < 0.50:
        return "Moderately variable"
    return "Highly variable"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(CLEANED_FILE, parse_dates=["datetime", "date"])
    total_records = len(df)

    daily_demand = df.groupby("date").size().reset_index(name="demand_count").sort_values("date")
    hourly_demand = df.groupby("hour").size().reset_index(name="demand_count").sort_values("hour")
    weekday_demand = (
        df.groupby(["weekday", "day_name"]).size().reset_index(name="demand_count").sort_values("weekday")
    )
    item_demand = df.groupby("item").size().reset_index(name="demand_count").sort_values("demand_count", ascending=False)
    item_demand["demand_percentage"] = (item_demand["demand_count"] / total_records * 100).round(2)
    item_demand = item_demand.reset_index(drop=True)

    monthly_demand = (
        df.groupby(["year", "month"]).size().reset_index(name="demand_count").sort_values(["year", "month"])
    )
    monthly_demand["month_start"] = pd.to_datetime(
        monthly_demand["year"].astype(str) + "-" + monthly_demand["month"].astype(str).str.zfill(2) + "-01"
    ).dt.date.astype(str)

    period_of_day_demand = df.groupby("period_of_day").size().reindex(PERIOD_ORDER, fill_value=0).reset_index()
    period_of_day_demand.columns = ["period_of_day", "demand_count"]

    day_type_daily = df.groupby(["date", "is_weekend"]).size().reset_index(name="daily_demand")
    weekend_vs_weekday_demand = (
        day_type_daily.groupby("is_weekend")
        .agg(days_observed=("date", "nunique"), demand_count=("daily_demand", "sum"), average_daily_demand=("daily_demand", "mean"))
        .reset_index()
    )
    weekend_vs_weekday_demand["day_type"] = weekend_vs_weekday_demand["is_weekend"].map(
        {True: "Weekend", False: "Weekday"}
    )
    weekend_vs_weekday_demand = weekend_vs_weekday_demand[
        ["day_type", "days_observed", "demand_count", "average_daily_demand"]
    ]
    weekend_vs_weekday_demand["average_daily_demand"] = weekend_vs_weekday_demand["average_daily_demand"].round(2)

    top_10_items = item_demand.head(10).copy()
    top_10_items.insert(0, "rank", range(1, len(top_10_items) + 1))

    daily_demand.to_csv(OUTPUT_DIR / "daily_demand.csv", index=False)
    hourly_demand.to_csv(OUTPUT_DIR / "hourly_demand.csv", index=False)
    weekday_demand.to_csv(OUTPUT_DIR / "weekday_demand.csv", index=False)
    item_demand.to_csv(OUTPUT_DIR / "item_demand.csv", index=False)
    monthly_demand.to_csv(OUTPUT_DIR / "monthly_demand.csv", index=False)
    period_of_day_demand.to_csv(OUTPUT_DIR / "period_of_day_demand.csv", index=False)
    weekend_vs_weekday_demand.to_csv(OUTPUT_DIR / "weekend_vs_weekday_demand.csv", index=False)
    top_10_items.to_csv(OUTPUT_DIR / "top_10_items.csv", index=False)

    busiest_date = daily_demand.loc[daily_demand["demand_count"].idxmax()]
    busiest_hour = hourly_demand.loc[hourly_demand["demand_count"].idxmax()]
    busiest_weekday = weekday_demand.loc[weekday_demand["demand_count"].idxmax()]
    peak_period = period_of_day_demand.loc[period_of_day_demand["demand_count"].idxmax()]
    top_5_items = item_demand.head(5).copy()
    top_5_share = top_5_items["demand_count"].sum() / total_records * 100
    coefficient_of_variation = daily_demand["demand_count"].std() / daily_demand["demand_count"].mean()

    demand_summary = pd.DataFrame(
        [
            {"metric": "total_item_records", "value": total_records},
            {"metric": "unique_transactions", "value": df["transaction_id"].nunique()},
            {"metric": "active_sales_days", "value": daily_demand["date"].nunique()},
            {"metric": "average_daily_demand", "value": round(daily_demand["demand_count"].mean(), 2)},
            {"metric": "daily_demand_standard_deviation", "value": round(daily_demand["demand_count"].std(), 2)},
            {"metric": "daily_demand_coefficient_of_variation", "value": round(coefficient_of_variation, 3)},
            {"metric": "demand_stability_label", "value": demand_variability_label(coefficient_of_variation)},
            {"metric": "busiest_date", "value": busiest_date["date"].date().isoformat()},
            {"metric": "busiest_date_demand", "value": int(busiest_date["demand_count"])},
            {"metric": "busiest_hour", "value": int(busiest_hour["hour"])},
            {"metric": "busiest_hour_demand", "value": int(busiest_hour["demand_count"])},
            {"metric": "busiest_weekday", "value": busiest_weekday["day_name"]},
            {"metric": "busiest_weekday_demand", "value": int(busiest_weekday["demand_count"])},
            {"metric": "peak_demand_period", "value": peak_period["period_of_day"]},
            {"metric": "peak_demand_period_count", "value": int(peak_period["demand_count"])},
            {
                "metric": "top_5_items",
                "value": "; ".join(
                    f"{row.item} ({int(row.demand_count)})" for row in top_5_items.itertuples(index=False)
                ),
            },
            {"metric": "top_5_demand_concentration_percent", "value": round(top_5_share, 2)},
        ]
    )
    demand_summary.to_csv(OUTPUT_DIR / "demand_summary.csv", index=False)

    plt.rcParams.update(
        {
            "axes.titlesize": 13,
            "axes.labelsize": 11,
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
            "legend.fontsize": 9,
        }
    )

    fig, ax = plt.subplots(figsize=(12, 5.5))
    ax.plot(daily_demand["date"], daily_demand["demand_count"], color="#2f6f8f", linewidth=1.8)
    ax.set_title("Daily Bakery Demand Trend")
    ax.set_xlabel("Sales Date")
    ax.set_ylabel("Item Records Sold")
    ax.grid(axis="y", alpha=0.25)
    ax.xaxis.set_major_locator(mdates.AutoDateLocator(minticks=6, maxticks=10))
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(ax.xaxis.get_major_locator()))
    save_chart(CHART_DIR / "daily_demand_trend.png")

    plt.figure(figsize=(10, 5.5))
    plt.bar(hourly_demand["hour"], hourly_demand["demand_count"], color="#2f6f8f")
    plt.title("Hourly Bakery Demand Pattern")
    plt.xlabel("Hour of Day")
    plt.ylabel("Item Records Sold")
    plt.xticks(hourly_demand["hour"])
    plt.grid(axis="y", alpha=0.25)
    save_chart(CHART_DIR / "hourly_demand_pattern.png")

    plt.figure(figsize=(9, 5.5))
    plt.bar(weekday_demand["day_name"], weekday_demand["demand_count"], color="#c06c5b")
    plt.title("Bakery Demand by Weekday")
    plt.xlabel("Day of Week")
    plt.ylabel("Item Records Sold")
    plt.xticks(rotation=25, ha="right")
    plt.grid(axis="y", alpha=0.25)
    save_chart(CHART_DIR / "weekday_demand.png")

    top_10_plot = top_10_items.sort_values("demand_count")
    plt.figure(figsize=(10, 5.5))
    plt.barh(top_10_plot["item"], top_10_plot["demand_count"], color="#4f8f5f")
    plt.title("Top 10 Bakery Items by Demand")
    plt.xlabel("Item Records Sold")
    plt.ylabel("Item")
    plt.grid(axis="x", alpha=0.25)
    save_chart(CHART_DIR / "top_10_items.png")

    plt.figure(figsize=(10, 5.5))
    plt.bar(period_of_day_demand["period_of_day"], period_of_day_demand["demand_count"], color="#7b5ea7")
    plt.title("Demand by Period of Day")
    plt.xlabel("Period of Day")
    plt.ylabel("Item Records Sold")
    plt.xticks(rotation=25, ha="right")
    plt.grid(axis="y", alpha=0.25)
    save_chart(CHART_DIR / "period_of_day_demand.png")

    plt.figure(figsize=(8, 5.5))
    plt.bar(
        weekend_vs_weekday_demand["day_type"],
        weekend_vs_weekday_demand["average_daily_demand"],
        color=["#6b8e23", "#d28b2f"],
    )
    plt.title("Average Daily Demand: Weekday vs Weekend")
    plt.xlabel("Day Type")
    plt.ylabel("Average Item Records Sold per Day")
    plt.grid(axis="y", alpha=0.25)
    save_chart(CHART_DIR / "weekend_vs_weekday_demand.png")

    print("Demand summaries and charts created from cleaned real transaction data.")


if __name__ == "__main__":
    main()
