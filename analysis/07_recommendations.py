"""Create recommendation and implementation matrices from analysis outputs."""

from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT_DIR / "outputs"


def metric_value(metrics_df, metric_name, default=""):
    match = metrics_df.loc[metrics_df["metric"] == metric_name, "value"]
    if match.empty:
        return default
    return str(match.iloc[0])


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    demand_summary = pd.read_csv(OUTPUT_DIR / "demand_summary.csv")
    top_10_items = pd.read_csv(OUTPUT_DIR / "top_10_items.csv")
    abc = pd.read_csv(OUTPUT_DIR / "abc_classification.csv")
    abc_summary = pd.read_csv(OUTPUT_DIR / "abc_summary_by_class.csv")
    eoq = pd.read_csv(OUTPUT_DIR / "eoq_reorder_point.csv")
    capacity = pd.read_csv(OUTPUT_DIR / "capacity_plan.csv")
    forecast_accuracy = pd.read_csv(OUTPUT_DIR / "forecast_accuracy_summary.csv")

    top_5_items = ", ".join(top_10_items.head(5)["item"].tolist())
    a_class_items = ", ".join(abc.loc[abc["abc_class"] == "A", "item"].tolist())
    a_summary = abc_summary.loc[abc_summary["abc_class"] == "A"].iloc[0]
    highest_eoq = eoq.loc[eoq["eoq"].idxmax()]
    highest_rop = eoq.loc[eoq["reorder_point"].idxmax()]
    shortage_hours = capacity.loc[capacity["capacity_status"] == "Capacity Shortage", "hour"].tolist()
    shortage_hour_text = ", ".join(f"{int(hour):02d}:00" for hour in shortage_hours) or "No shortage hours"
    peak_capacity_hour = capacity.loc[capacity["hourly_demand"].idxmax()]
    forecast_row = forecast_accuracy.iloc[0]

    recommendation_rows = [
        {
            "problem_area": "Inventory prioritization",
            "evidence_from_analysis": (
                f"A-class items are {a_class_items}; they contribute "
                f"{a_summary['percentage_of_total_demand']:.2f}% of total demand."
            ),
            "recommended_action": "Prioritize A-class items for strict stock control and daily review.",
            "expected_operational_benefit": "Lower stockout risk for the products responsible for most demand.",
            "implementation_difficulty": "Medium",
            "responsible_workstream": "ABC Analysis",
        },
        {
            "problem_area": "Order quantity planning",
            "evidence_from_analysis": f"{highest_eoq['item']} has the highest EOQ at {highest_eoq['eoq']:.2f} units.",
            "recommended_action": "Set EOQ-based ordering policies for A-class items.",
            "expected_operational_benefit": "Better balance between ordering frequency and holding cost.",
            "implementation_difficulty": "Medium",
            "responsible_workstream": "EOQ and Reorder Point",
        },
        {
            "problem_area": "Replenishment timing",
            "evidence_from_analysis": (
                f"{highest_rop['item']} has the highest reorder point at "
                f"{highest_rop['reorder_point']:.2f} units."
            ),
            "recommended_action": "Use reorder points and safety stock as replenishment triggers for high-demand items.",
            "expected_operational_benefit": "More reliable product availability during lead time.",
            "implementation_difficulty": "Medium",
            "responsible_workstream": "EOQ and Reorder Point",
        },
        {
            "problem_area": "Peak-hour service capacity",
            "evidence_from_analysis": (
                f"Peak observed hourly demand is {int(peak_capacity_hour['hourly_demand'])} item records at "
                f"{int(peak_capacity_hour['hour']):02d}:00; shortage hours are {shortage_hour_text}."
            ),
            "recommended_action": "Increase staff or preparation capacity during peak hours.",
            "expected_operational_benefit": "Shorter queues and improved service reliability during high-load periods.",
            "implementation_difficulty": "Medium",
            "responsible_workstream": "Capacity Planning",
        },
        {
            "problem_area": "Production planning",
            "evidence_from_analysis": (
                f"The top five items are {top_5_items}; the busiest hour is "
                f"{int(float(metric_value(demand_summary, 'busiest_hour', 0))):02d}:00."
            ),
            "recommended_action": "Prepare high-demand items before morning and lunch peak periods.",
            "expected_operational_benefit": "Faster fulfillment and fewer peak-period product shortages.",
            "implementation_difficulty": "Low",
            "responsible_workstream": "Demand Analysis",
        },
        {
            "problem_area": "Short-term forecasting",
            "evidence_from_analysis": (
                f"The better forecast method is {forecast_row['better_method']} with 3-day MAPE "
                f"{forecast_row['mape_3_day_moving_average']:.2f}% and 7-day MAPE "
                f"{forecast_row['mape_7_day_moving_average']:.2f}%."
            ),
            "recommended_action": "Use moving average forecasts for short-term production planning.",
            "expected_operational_benefit": "More disciplined daily preparation and purchasing quantities.",
            "implementation_difficulty": "Low",
            "responsible_workstream": "Forecasting and Recommendations",
        },
        {
            "problem_area": "Low-demand product review",
            "evidence_from_analysis": (
                f"C-class items represent "
                f"{abc_summary.loc[abc_summary['abc_class'] == 'C', 'percentage_of_total_items'].iloc[0]:.2f}% "
                "of items but a small share of demand."
            ),
            "recommended_action": "Review C-class items for possible reduction, bundling, or promotion.",
            "expected_operational_benefit": "Less complexity and lower slow-moving inventory exposure.",
            "implementation_difficulty": "Medium",
            "responsible_workstream": "ABC Analysis",
        },
        {
            "problem_area": "Management control cycle",
            "evidence_from_analysis": "Demand patterns, ABC classes, EOQ values, and capacity gaps change when new data is added.",
            "recommended_action": "Track demand weekly and update assumptions monthly.",
            "expected_operational_benefit": "Keeps planning parameters aligned with actual demand behavior.",
            "implementation_difficulty": "Low",
            "responsible_workstream": "Forecasting and Recommendations",
        },
    ]

    recommendation_matrix = pd.DataFrame(recommendation_rows)
    recommendation_matrix.to_csv(OUTPUT_DIR / "recommendation_matrix.csv", index=False)

    implementation_plan = pd.DataFrame(
        [
            {
                "phase": "Phase 1",
                "timeline": "Week 1",
                "action": "Confirm cleaned dataset, top items, peak hours, and A-class products.",
                "owner": "Bushra Khan and Mariam",
                "resources_needed": "Cleaned CSVs, demand charts, ABC Pareto chart",
                "risk": "Misreading item-record demand as customer count",
                "mitigation": "State that product demand is measured by item records throughout the report.",
            },
            {
                "phase": "Phase 2",
                "timeline": "Week 2",
                "action": "Apply EOQ, safety stock, and reorder point policies to A-class items.",
                "owner": "Muhammad Arsal",
                "resources_needed": "EOQ/ROP table and synthetic operational assumptions",
                "risk": "Assumptions may not match a real bakery's exact costs",
                "mitigation": "Label assumptions clearly and update them if actual supplier data becomes available.",
            },
            {
                "phase": "Phase 3",
                "timeline": "Week 2",
                "action": "Adjust peak-hour staffing and prepare top items before high-demand periods.",
                "owner": "Rukh e Zahra",
                "resources_needed": "Capacity plan, staff schedule, peak-hour chart",
                "risk": "Overstaffing in quieter periods",
                "mitigation": "Use cross-trained support only during identified shortage or high-utilization hours.",
            },
            {
                "phase": "Phase 4",
                "timeline": "Week 3 onward",
                "action": "Use moving average forecasts in weekly production and purchasing reviews.",
                "owner": "Zainab Bilal",
                "resources_needed": "Forecast results, forecast accuracy summary, weekly demand update",
                "risk": "Moving average may lag after unusual events",
                "mitigation": "Use the forecast as a baseline and manually adjust for holidays, promotions, or closures.",
            },
            {
                "phase": "Phase 5",
                "timeline": "Monthly",
                "action": "Review recommendation matrix and update assumptions, ABC classes, and staffing rules.",
                "owner": "All team members",
                "resources_needed": "Latest transaction extract and updated assumptions file",
                "risk": "Old planning parameters may become outdated",
                "mitigation": "Schedule a monthly parameter review and document any changes in the appendix.",
            },
        ]
    )
    implementation_plan.to_csv(OUTPUT_DIR / "implementation_plan.csv", index=False)

    print("Recommendation matrix and implementation plan created.")


if __name__ == "__main__":
    main()
