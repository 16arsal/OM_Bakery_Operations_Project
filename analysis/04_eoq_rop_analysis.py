"""Calculate EOQ, safety stock, and reorder points for A-class bakery items."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"
ABC_FILE = OUTPUT_DIR / "abc_classification.csv"
CLEANED_FILE = DATA_DIR / "bakery_sales_cleaned.csv"
ASSUMPTIONS_FILE = DATA_DIR / "synthetic_operational_assumptions.csv"
CHART_DPI = 300

ITEM_COST_PRICE = {
    "Coffee": (0.55, 2.30),
    "Bread": (0.75, 2.60),
    "Tea": (0.30, 1.80),
    "Cake": (3.20, 7.50),
    "Pastry": (0.95, 2.75),
    "Sandwich": (2.00, 5.50),
    "Medialuna": (0.80, 2.40),
    "Hot Chocolate": (0.65, 2.75),
    "Cookies": (0.55, 1.80),
    "Brownie": (0.85, 2.60),
    "Farm House": (1.30, 3.80),
    "Muffin": (0.90, 2.70),
    "Alfajores": (0.70, 2.20),
    "Juice": (0.95, 2.80),
    "Soup": (1.40, 4.20),
    "Scone": (0.75, 2.30),
    "Toast": (0.55, 2.10),
}

SERVICE_LEVELS = [
    (0.97, 1.88),
    (0.95, 1.65),
    (0.90, 1.28),
]


def infer_cost_price(item):
    """Provide a simple item-specific fallback for products outside the mapping."""
    words = item.lower()
    if "coffee" in words or "tea" in words:
        return 0.45, 2.00
    if "cake" in words or "tart" in words:
        return 2.60, 6.50
    if "bread" in words or "baguette" in words:
        return 0.90, 2.80
    if "sandwich" in words or "brunch" in words:
        return 2.20, 5.80
    return 0.90, 2.60


def lead_time_for_item(item):
    item_lower = item.lower()
    if any(word in item_lower for word in ["coffee", "tea", "chocolate", "juice"]):
        return 1
    if any(word in item_lower for word in ["bread", "pastry", "medialuna", "cookies", "brownie", "muffin"]):
        return 2
    return 3


def create_assumptions(a_class_items, daily_std_by_item):
    """Create transparent academic assumptions for EOQ and ROP calculations."""
    rows = []
    for position, row in enumerate(a_class_items.itertuples(index=False), start=1):
        unit_cost, selling_price = ITEM_COST_PRICE.get(row.item, infer_cost_price(row.item))
        service_level, z_score = SERVICE_LEVELS[0] if position <= 5 else SERVICE_LEVELS[1] if position <= 12 else SERVICE_LEVELS[2]
        observed_std = float(daily_std_by_item.get(row.item, 0))

        rows.append(
            {
                "item": row.item,
                "unit_cost": round(unit_cost, 2),
                "selling_price": round(selling_price, 2),
                "ordering_cost": round(14 + (position % 6) * 1.75 + unit_cost * 3.5, 2),
                "annual_holding_rate": round(0.18 + (position % 5) * 0.015, 3),
                "lead_time_days": lead_time_for_item(row.item),
                "service_level": service_level,
                "z_score": z_score,
                "daily_demand_std": round(max(0.75, observed_std * 1.05 + 0.15), 2),
            }
        )

    return pd.DataFrame(rows)


def plot_horizontal_bar(df, value_column, filename, title, xlabel, color):
    plot_df = df.sort_values(value_column, ascending=True)
    height = max(5.5, 0.38 * len(plot_df))
    plt.figure(figsize=(10, height))
    plt.barh(plot_df["item"], plot_df[value_column], color=color)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("A-Class Item")
    plt.grid(axis="x", alpha=0.25)
    plt.tight_layout()
    plt.savefig(CHART_DIR / filename, dpi=CHART_DPI)
    plt.close()


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    abc = pd.read_csv(ABC_FILE)
    cleaned = pd.read_csv(CLEANED_FILE, parse_dates=["date"])
    active_days = cleaned["date"].nunique()

    daily_item_demand = cleaned.groupby(["date", "item"]).size().unstack(fill_value=0)
    daily_std_by_item = daily_item_demand.std().to_dict()

    a_class_items = abc.loc[abc["abc_class"] == "A"].copy()
    if a_class_items.empty:
        raise ValueError("ABC analysis produced no A-class items. Check abc_classification.csv before EOQ analysis.")

    assumptions = create_assumptions(a_class_items, daily_std_by_item)
    assumptions.to_csv(ASSUMPTIONS_FILE, index=False)

    eoq = a_class_items.merge(assumptions, on="item", how="left")
    eoq["average_daily_demand"] = eoq["demand_count"] / active_days
    eoq["annual_demand"] = eoq["average_daily_demand"] * 365
    eoq["holding_cost_per_unit"] = eoq["unit_cost"] * eoq["annual_holding_rate"]
    eoq["eoq"] = np.sqrt((2 * eoq["annual_demand"] * eoq["ordering_cost"]) / eoq["holding_cost_per_unit"])
    eoq["safety_stock"] = eoq["z_score"] * eoq["daily_demand_std"] * np.sqrt(eoq["lead_time_days"])
    eoq["reorder_point"] = eoq["average_daily_demand"] * eoq["lead_time_days"] + eoq["safety_stock"]
    eoq["estimated_number_of_orders_per_year"] = eoq["annual_demand"] / eoq["eoq"]
    eoq["estimated_order_cycle_days"] = 365 / eoq["estimated_number_of_orders_per_year"]

    numeric_columns = [
        "demand_percentage",
        "cumulative_demand_percentage",
        "unit_cost",
        "selling_price",
        "ordering_cost",
        "annual_holding_rate",
        "service_level",
        "z_score",
        "daily_demand_std",
        "average_daily_demand",
        "annual_demand",
        "holding_cost_per_unit",
        "eoq",
        "safety_stock",
        "reorder_point",
        "estimated_number_of_orders_per_year",
        "estimated_order_cycle_days",
    ]
    eoq[numeric_columns] = eoq[numeric_columns].round(2)

    output_columns = [
        "item",
        "abc_class",
        "demand_count",
        "annual_demand",
        "average_daily_demand",
        "unit_cost",
        "selling_price",
        "ordering_cost",
        "annual_holding_rate",
        "holding_cost_per_unit",
        "lead_time_days",
        "service_level",
        "z_score",
        "daily_demand_std",
        "eoq",
        "safety_stock",
        "reorder_point",
        "estimated_number_of_orders_per_year",
        "estimated_order_cycle_days",
    ]
    eoq = eoq[output_columns].sort_values("eoq", ascending=False).reset_index(drop=True)
    eoq.to_csv(OUTPUT_DIR / "eoq_reorder_point.csv", index=False)

    plot_horizontal_bar(
        eoq,
        "eoq",
        "eoq_by_item.png",
        "Economic Order Quantity for A-Class Bakery Items",
        "EOQ (Units)",
        "#4f8f5f",
    )
    plot_horizontal_bar(
        eoq,
        "reorder_point",
        "reorder_point_by_item.png",
        "Reorder Point for A-Class Bakery Items",
        "Reorder Point (Units)",
        "#2f6f8f",
    )
    plot_horizontal_bar(
        eoq,
        "safety_stock",
        "safety_stock_by_item.png",
        "Safety Stock for A-Class Bakery Items",
        "Safety Stock (Units)",
        "#c06c5b",
    )

    print("EOQ, safety stock, reorder points, and operational assumptions created.")


if __name__ == "__main__":
    main()
