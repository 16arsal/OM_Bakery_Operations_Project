"""Estimate hourly staffing needs for bakery capacity planning."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"
CLEANED_FILE = DATA_DIR / "bakery_sales_cleaned.csv"
CHART_DPI = 300

ASSUMED_CAPACITY_PER_STAFF = 25


def current_staff_for_hour(hour):
    """Use 2 staff in morning and lunch peaks, otherwise 1 staff."""
    if 7 <= hour <= 10 or 12 <= hour <= 14:
        return 2
    return 1


def classify_capacity_status(utilization_percentage, capacity_gap):
    if capacity_gap > 0:
        return "Capacity Shortage"
    if utilization_percentage >= 85:
        return "High Utilization"
    if utilization_percentage >= 60:
        return "Balanced"
    return "Underutilized"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(CLEANED_FILE, parse_dates=["date"])
    dates = sorted(df["date"].drop_duplicates())
    hours = list(range(24))

    hourly_by_day = df.groupby(["date", "hour"]).size().rename("item_records").reset_index()
    complete_index = pd.MultiIndex.from_product([dates, hours], names=["date", "hour"])
    hourly_by_day = (
        hourly_by_day.set_index(["date", "hour"])
        .reindex(complete_index, fill_value=0)
        .reset_index()
    )

    capacity = (
        hourly_by_day.groupby("hour")
        .agg(hourly_demand=("item_records", "max"), average_hourly_demand=("item_records", "mean"))
        .reset_index()
    )
    capacity["average_hourly_demand"] = capacity["average_hourly_demand"].round(2)
    capacity["assumed_capacity_per_staff"] = ASSUMED_CAPACITY_PER_STAFF
    capacity["current_staff"] = capacity["hour"].apply(current_staff_for_hour)
    capacity["total_current_capacity"] = capacity["assumed_capacity_per_staff"] * capacity["current_staff"]
    capacity["required_staff"] = np.ceil(capacity["hourly_demand"] / ASSUMED_CAPACITY_PER_STAFF).astype(int)
    capacity["required_staff"] = capacity["required_staff"].where(capacity["hourly_demand"] > 0, 0)
    capacity["utilization_percentage"] = (
        capacity["hourly_demand"] / capacity["total_current_capacity"] * 100
    ).round(2)
    capacity["capacity_gap"] = capacity["hourly_demand"] - capacity["total_current_capacity"]
    capacity["additional_staff_needed"] = (capacity["required_staff"] - capacity["current_staff"]).clip(lower=0)
    capacity["capacity_status"] = capacity.apply(
        lambda row: classify_capacity_status(row["utilization_percentage"], row["capacity_gap"]),
        axis=1,
    )

    output_columns = [
        "hour",
        "hourly_demand",
        "average_hourly_demand",
        "assumed_capacity_per_staff",
        "current_staff",
        "total_current_capacity",
        "required_staff",
        "utilization_percentage",
        "capacity_gap",
        "additional_staff_needed",
        "capacity_status",
    ]
    capacity = capacity[output_columns]
    capacity.to_csv(OUTPUT_DIR / "capacity_plan.csv", index=False)

    busiest_hour = capacity.loc[capacity["hourly_demand"].idxmax()]
    highest_utilization = capacity.loc[capacity["utilization_percentage"].idxmax()]
    shortage_hours = capacity.loc[capacity["capacity_status"] == "Capacity Shortage", "hour"].tolist()
    high_utilization_hours = capacity.loc[capacity["capacity_status"] == "High Utilization", "hour"].tolist()

    capacity_summary = pd.DataFrame(
        [
            {"metric": "capacity_basis", "value": "Peak item records observed for each clock hour"},
            {"metric": "assumed_capacity_per_staff", "value": ASSUMED_CAPACITY_PER_STAFF},
            {"metric": "normal_hours_staff", "value": 1},
            {"metric": "morning_peak_and_lunch_peak_staff", "value": 2},
            {"metric": "highest_demand_hour", "value": int(busiest_hour["hour"])},
            {"metric": "highest_hourly_demand", "value": int(busiest_hour["hourly_demand"])},
            {"metric": "highest_utilization_hour", "value": int(highest_utilization["hour"])},
            {"metric": "highest_utilization_percentage", "value": float(highest_utilization["utilization_percentage"])},
            {"metric": "capacity_shortage_hours", "value": ", ".join(f"{hour:02d}:00" for hour in shortage_hours) or "None"},
            {
                "metric": "high_utilization_hours",
                "value": ", ".join(f"{hour:02d}:00" for hour in high_utilization_hours) or "None",
            },
            {"metric": "capacity_status_basis", "value": "Item records per hour"},
        ]
    )
    capacity_summary.to_csv(OUTPUT_DIR / "capacity_summary.csv", index=False)

    plt.figure(figsize=(11, 5.8))
    plt.plot(capacity["hour"], capacity["hourly_demand"], marker="o", linewidth=2, label="Peak Hourly Demand")
    plt.plot(
        capacity["hour"],
        capacity["total_current_capacity"],
        marker="s",
        linewidth=2,
        label="Current Staff Capacity",
    )
    plt.title("Hourly Capacity vs Peak Demand")
    plt.xlabel("Hour of Day")
    plt.ylabel("Item Records per Hour")
    plt.xticks(capacity["hour"])
    plt.grid(axis="y", alpha=0.25)
    plt.legend()
    plt.tight_layout()
    plt.savefig(CHART_DIR / "hourly_capacity_vs_demand.png", dpi=CHART_DPI)
    plt.close()

    colors = np.where(capacity["capacity_gap"] > 0, "#c94f4f", "#4f8f5f")
    plt.figure(figsize=(11, 5.8))
    plt.bar(capacity["hour"], capacity["capacity_gap"], color=colors)
    plt.axhline(0, color="black", linewidth=1)
    plt.title("Hourly Capacity Gap")
    plt.xlabel("Hour of Day")
    plt.ylabel("Demand Minus Current Capacity")
    plt.xticks(capacity["hour"])
    plt.grid(axis="y", alpha=0.25)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "hourly_capacity_gap.png", dpi=CHART_DPI)
    plt.close()

    width = 0.38
    x_positions = np.arange(len(capacity))
    plt.figure(figsize=(11, 5.8))
    plt.bar(x_positions - width / 2, capacity["current_staff"], width=width, label="Current Staff", color="#2f6f8f")
    plt.bar(x_positions + width / 2, capacity["required_staff"], width=width, label="Required Staff", color="#d28b2f")
    plt.title("Staff Required by Hour")
    plt.xlabel("Hour of Day")
    plt.ylabel("Number of Staff")
    plt.xticks(x_positions, capacity["hour"])
    plt.grid(axis="y", alpha=0.25)
    plt.legend()
    plt.tight_layout()
    plt.savefig(CHART_DIR / "staff_required_by_hour.png", dpi=CHART_DPI)
    plt.close()

    print("Capacity plan, summary, and staffing charts created using item-record capacity assumptions.")


if __name__ == "__main__":
    main()
