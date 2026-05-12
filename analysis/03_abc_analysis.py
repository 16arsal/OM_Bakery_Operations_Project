"""Perform ABC inventory classification using real item demand counts."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"
CLEANED_FILE = DATA_DIR / "bakery_sales_cleaned.csv"
CHART_DPI = 300


def classify_abc(cumulative_percentage):
    """Classify items using cumulative demand share."""
    if cumulative_percentage <= 80:
        return "A"
    if cumulative_percentage <= 95:
        return "B"
    return "C"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(CLEANED_FILE)
    total_demand = len(df)

    abc = df.groupby("item").size().reset_index(name="demand_count")
    abc = abc.sort_values("demand_count", ascending=False).reset_index(drop=True)
    abc["demand_percentage"] = abc["demand_count"] / total_demand * 100
    abc["cumulative_demand_percentage"] = abc["demand_percentage"].cumsum()
    abc["abc_class"] = abc["cumulative_demand_percentage"].apply(classify_abc)

    abc_output = abc.copy()
    abc_output["demand_percentage"] = abc_output["demand_percentage"].round(2)
    abc_output["cumulative_demand_percentage"] = abc_output["cumulative_demand_percentage"].round(2)
    abc_output.to_csv(OUTPUT_DIR / "abc_classification.csv", index=False)

    summary = (
        abc.groupby("abc_class")
        .agg(number_of_items=("item", "count"), total_demand=("demand_count", "sum"))
        .reindex(["A", "B", "C"], fill_value=0)
        .reset_index()
    )
    summary["percentage_of_total_items"] = (summary["number_of_items"] / len(abc) * 100).round(2)
    summary["percentage_of_total_demand"] = (summary["total_demand"] / total_demand * 100).round(2)
    summary.to_csv(OUTPUT_DIR / "abc_summary_by_class.csv", index=False)

    ranks = range(1, len(abc) + 1)
    fig, ax1 = plt.subplots(figsize=(14, 6.5))
    ax1.bar(ranks, abc["demand_count"], color="#2f6f8f", width=0.85, label="Item Demand")
    ax1.set_title("ABC Pareto Chart for Bakery Item Demand")
    ax1.set_xlabel("Items Ranked by Demand")
    ax1.set_ylabel("Item Records Sold")
    ax1.grid(axis="y", alpha=0.25)

    ax2 = ax1.twinx()
    ax2.plot(ranks, abc["cumulative_demand_percentage"], color="#c94f4f", linewidth=2.2, label="Cumulative Demand %")
    ax2.axhline(80, color="#4f8f5f", linestyle="--", linewidth=1.5, label="80% A Threshold")
    ax2.axhline(95, color="#d28b2f", linestyle="--", linewidth=1.5, label="95% B Threshold")
    ax2.set_ylabel("Cumulative Demand (%)")
    ax2.set_ylim(0, 105)

    tick_positions = sorted(set([1, 5, 10, 20, 40, 60, 80, len(abc)]))
    tick_positions = [position for position in tick_positions if position <= len(abc)]
    ax1.set_xticks(tick_positions)
    ax1.set_xticklabels([str(position) for position in tick_positions])

    handles1, labels1 = ax1.get_legend_handles_labels()
    handles2, labels2 = ax2.get_legend_handles_labels()
    ax2.legend(handles1 + handles2, labels1 + labels2, loc="lower right")

    fig.tight_layout()
    fig.savefig(CHART_DIR / "abc_pareto_chart.png", dpi=CHART_DPI)
    plt.close(fig)

    print("ABC classification, class summary, and Pareto chart created.")


if __name__ == "__main__":
    main()
