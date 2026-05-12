"""Generate report, presentation, viva, README, context, and quality-check assets."""

from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"
REPORT_DIR = ROOT_DIR / "report_assets"

PROJECT_TITLE = "Operations Management Analysis of a Bakery: Demand Forecasting, Inventory Control, and Capacity Planning"
DATASET_SOURCE = "Kaggle Dataset: Transactions from a Bakery"
DATASET_LINK = "https://www.kaggle.com/datasets/sulmansarwar/transactions-from-a-bakery"
ASSUMPTION_NOTE = (
    "The transaction data is real/public, while internal cost and capacity variables are synthetic assumptions for "
    "academic Operations Management analysis because they are not included in the public dataset."
)

TEAM = [
    ("Bushra Khan", "2022139", "Demand Analysis"),
    ("Mariam", "2022208", "ABC Analysis"),
    ("Muhammad Arsal", "2022350", "EOQ and Reorder Point"),
    ("Rukh e Zahra", "2022508", "Capacity Planning"),
    ("Zainab Bilal", "2022635", "Forecasting and Final Recommendations"),
]


def read_csv(relative_path, **kwargs):
    return pd.read_csv(ROOT_DIR / relative_path, **kwargs)


def clean_cell(value):
    if pd.isna(value):
        return ""
    return str(value).replace("|", "/").replace("\n", "<br>")


def md_table(headers, rows):
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(clean_cell(value) for value in row) + " |")
    return "\n".join(lines)


def df_table(df, columns=None, headers=None, max_rows=None, formatters=None):
    if columns is None:
        columns = list(df.columns)
    if headers is None:
        headers = [column.replace("_", " ").title() for column in columns]
    if max_rows is not None:
        df = df.head(max_rows)
    formatters = formatters or {}
    rows = []
    for _, row in df.iterrows():
        output_row = []
        for column in columns:
            value = row[column]
            if column in formatters:
                value = formatters[column](value)
            output_row.append(value)
        rows.append(output_row)
    return md_table(headers, rows)


def comma(value):
    if pd.isna(value) or value == "":
        return ""
    return f"{int(round(float(value))):,}"


def number(value, decimals=2):
    if pd.isna(value) or value == "":
        return ""
    return f"{float(value):,.{decimals}f}"


def percent(value):
    if pd.isna(value) or value == "":
        return ""
    return f"{float(value):.2f}%"


def hour_label(value):
    return f"{int(float(value)):02d}:00"


def metric_dict(df):
    return {str(row["metric"]): row["value"] for _, row in df.iterrows()}


def load_context():
    context = {
        "quality": read_csv("outputs/data_quality_summary.csv"),
        "raw_profile": read_csv("outputs/raw_data_profile.csv"),
        "demand_summary": read_csv("outputs/demand_summary.csv"),
        "daily": read_csv("outputs/daily_demand.csv", parse_dates=["date"]),
        "hourly": read_csv("outputs/hourly_demand.csv"),
        "weekday": read_csv("outputs/weekday_demand.csv"),
        "item": read_csv("outputs/item_demand.csv"),
        "top10": read_csv("outputs/top_10_items.csv"),
        "monthly": read_csv("outputs/monthly_demand.csv"),
        "period": read_csv("outputs/period_of_day_demand.csv"),
        "weekend": read_csv("outputs/weekend_vs_weekday_demand.csv"),
        "abc": read_csv("outputs/abc_classification.csv"),
        "abc_summary": read_csv("outputs/abc_summary_by_class.csv"),
        "assumptions": read_csv("data/synthetic_operational_assumptions.csv"),
        "eoq": read_csv("outputs/eoq_reorder_point.csv"),
        "capacity": read_csv("outputs/capacity_plan.csv"),
        "capacity_summary": read_csv("outputs/capacity_summary.csv"),
        "forecast": read_csv("outputs/forecast_results.csv", parse_dates=["date"]),
        "forecast_accuracy": read_csv("outputs/forecast_accuracy_summary.csv"),
        "recommendations": read_csv("outputs/recommendation_matrix.csv"),
        "implementation": read_csv("outputs/implementation_plan.csv"),
    }
    context["quality_row"] = context["quality"].iloc[0]
    context["demand_metrics"] = metric_dict(context["demand_summary"])
    context["capacity_metrics"] = metric_dict(context["capacity_summary"])
    context["forecast_row"] = context["forecast_accuracy"].iloc[0]
    context["a_items"] = context["abc"].loc[context["abc"]["abc_class"] == "A"].copy()
    context["top5_names"] = context["top10"].head(5)["item"].tolist()
    context["highest_eoq"] = context["eoq"].loc[context["eoq"]["eoq"].idxmax()]
    context["highest_rop"] = context["eoq"].loc[context["eoq"]["reorder_point"].idxmax()]
    context["highest_safety_stock"] = context["eoq"].loc[context["eoq"]["safety_stock"].idxmax()]
    context["shortage_rows"] = context["capacity"].loc[context["capacity"]["capacity_status"] == "Capacity Shortage"].copy()
    return context


def dataset_summary_rows(ctx):
    quality = ctx["quality_row"]
    demand = ctx["demand_metrics"]
    return [
        ["Dataset source", f"{DATASET_SOURCE} ({DATASET_LINK})"],
        ["Raw row count", comma(quality["raw_rows"])],
        ["Cleaned item records", comma(quality["cleaned_rows"])],
        ["Rows removed during cleaning", comma(quality["rows_removed"])],
        ["Unique transactions", comma(quality["unique_transactions"])],
        ["Unique items", comma(quality["unique_items"])],
        ["Date range", f"{quality['start_date']} to {quality['end_date']}"],
        ["Busiest date", f"{demand['busiest_date']} with {comma(demand['busiest_date_demand'])} item records"],
        ["Busiest hour", f"{hour_label(demand['busiest_hour'])} with {comma(demand['busiest_hour_demand'])} item records"],
        ["Busiest weekday", f"{demand['busiest_weekday']} with {comma(demand['busiest_weekday_demand'])} item records"],
        ["Demand variability", demand["demand_stability_label"]],
    ]


def write_final_results_summary(ctx):
    quality = ctx["quality_row"]
    demand = ctx["demand_metrics"]
    forecast = ctx["forecast_row"]
    a_summary = ctx["abc_summary"].loc[ctx["abc_summary"]["abc_class"] == "A"].iloc[0]
    a_item_text = ", ".join(ctx["a_items"]["item"].tolist())
    top5_text = ", ".join(ctx["top5_names"])
    shortage_text = ctx["capacity_metrics"]["capacity_shortage_hours"]
    weekend = ctx["weekend"]
    higher_day_type = weekend.loc[weekend["average_daily_demand"].idxmax()]

    contribution_rows = [[name, reg, workstream] for name, reg, workstream in TEAM]

    content = f"""# Final Results Summary

## Project Title

**{PROJECT_TITLE}**

## Team Members

{md_table(["Name", "Registration Number", "Primary Workstream"], contribution_rows)}

## Dataset Source

The project uses **{DATASET_SOURCE}** from Kaggle: {DATASET_LINK}

{ASSUMPTION_NOTE}

## Executive Summary

This project applies Operations Management tools to real/public bakery transaction records. The cleaned dataset contains {comma(quality['cleaned_rows'])} item records, {comma(quality['unique_transactions'])} unique transactions, and {comma(quality['unique_items'])} unique products across {quality['start_date']} to {quality['end_date']}. Demand is moderately variable, with the busiest date on {demand['busiest_date']} and the busiest hour at {hour_label(demand['busiest_hour'])}. The top five items are {top5_text}, which together account for {percent(demand['top_5_demand_concentration_percent'])} of item demand.

The analysis shows that A-class products require strict inventory control, EOQ and reorder-point rules should focus on the highest-demand items, and staffing should be strengthened during the identified capacity shortage hours: {shortage_text}. Forecasting results show that the {forecast['better_method']} produced the lower MAPE in this run.

## Problem Statement

The bakery faces variation in product demand across items, hours, weekdays, and months. Without structured planning, this can lead to stockouts of high-demand products, over-attention to low-demand products, inefficient order quantities, and insufficient service capacity during peak hours.

## Objectives

- Analyze demand patterns by date, hour, weekday, month, item, period of day, and weekend status.
- Classify products using ABC inventory analysis.
- Calculate EOQ, safety stock, and reorder points for A-class items.
- Assess staffing capacity by hour using an item-record capacity assumption.
- Forecast short-term daily demand using 3-day and 7-day moving averages.
- Convert findings into a practical recommendation and implementation plan.

## Dataset Summary

{md_table(["Metric", "Result"], dataset_summary_rows(ctx))}

## Methodology Summary

The dataset was cleaned by standardizing item names, parsing date and time fields, creating datetime-based variables, and removing non-product entries. Demand analysis used item records as the demand unit. ABC classification used cumulative item demand percentages. EOQ and reorder point calculations used synthetic cost, holding, lead-time, service-level, and demand-variation assumptions for A-class items. Capacity planning compared peak observed item-record demand by clock hour against an assumed staff handling rate of 25 item records per hour. Forecasting compared 3-day and 7-day moving average methods.

## Demand Analysis Findings

- Total cleaned demand: {comma(quality['cleaned_rows'])} item records.
- Busiest date: {demand['busiest_date']} with {comma(demand['busiest_date_demand'])} item records.
- Busiest hour: {hour_label(demand['busiest_hour'])} with {comma(demand['busiest_hour_demand'])} item records across the full dataset.
- Busiest weekday: {demand['busiest_weekday']} with {comma(demand['busiest_weekday_demand'])} item records.
- Peak period of day: {demand['peak_demand_period']} with {comma(demand['peak_demand_period_count'])} item records.
- Demand appears {str(demand['demand_stability_label']).lower()} based on a daily coefficient of variation of {number(demand['daily_demand_coefficient_of_variation'], 3)}.
- The higher average daily demand occurs on {higher_day_type['day_type']} days at {number(higher_day_type['average_daily_demand'])} item records per day.

## ABC Analysis Findings

ABC analysis identified {comma(a_summary['number_of_items'])} A-class items, representing {percent(a_summary['percentage_of_total_items'])} of unique items and {percent(a_summary['percentage_of_total_demand'])} of total demand. The A-class items are: {a_item_text}. Operationally, these products should receive the most frequent review because a shortage in these items would affect most customer demand.

A-class items should be monitored daily, B-class items can be reviewed weekly, and C-class items can be reviewed less frequently or considered for bundling, promotion, or menu simplification.

## EOQ and Reorder Point Findings

EOQ and reorder point calculations were applied only to A-class items. {ctx['highest_eoq']['item']} has the highest EOQ at {number(ctx['highest_eoq']['eoq'])} units, while {ctx['highest_rop']['item']} has the highest reorder point at {number(ctx['highest_rop']['reorder_point'])} units. Reorder points differ because demand, lead time, safety stock, z-score, and demand variability differ by item. These policies reduce stockout risk by triggering replenishment before inventory is fully depleted.

## Capacity Planning Findings

Capacity planning uses item records as the capacity basis. One staff member is assumed to handle 25 item records per hour. Normal hours have 1 staff member, while morning peak and lunch peak hours have 2 staff members. The highest observed hourly demand is {comma(ctx['capacity_metrics']['highest_hourly_demand'])} item records at {hour_label(ctx['capacity_metrics']['highest_demand_hour'])}. Capacity shortage hours are {shortage_text}. The bakery should support these hours with extra staff, cross-trained help, or batch preparation of high-demand products before the peak.

## Forecasting Findings

The 7-day moving average is smoother than the 3-day moving average because it uses a longer demand history. In this run, the {forecast['better_method']} had lower forecast error, with 3-day MAE of {number(forecast['mae_3_day_moving_average'])}, 3-day MAPE of {percent(forecast['mape_3_day_moving_average'])}, 7-day MAE of {number(forecast['mae_7_day_moving_average'])}, and 7-day MAPE of {percent(forecast['mape_7_day_moving_average'])}. Moving average forecasting is suitable for short-term bakery planning because it is transparent, easy to update, and directly connected to recent demand.

## Overall Key Findings

- Demand is concentrated in a small group of products, especially Coffee and Bread.
- The top five items contribute {percent(demand['top_5_demand_concentration_percent'])} of total demand.
- Lunch Peak is the strongest period of day in item-record demand.
- A-class items represent a small share of items but the majority of demand.
- EOQ and reorder points provide a structured replenishment policy for priority items.
- Capacity shortages occur during selected high-load hours and should be managed through staffing and preparation planning.
- Forecasting should be used as a baseline, with manual adjustment for holidays, events, weather, or promotions.

## Final Recommendations

- Prioritize A-class items for strict stock control.
- Set EOQ-based ordering policies for A-class items.
- Use reorder points and safety stock for high-demand items.
- Increase staff or preparation capacity during identified peak shortage hours.
- Use moving average forecasts for short-term production planning.
- Review C-class items for possible reduction, bundling, or promotion.
- Prepare high-demand items before morning and lunch peak periods.
- Track demand weekly and update assumptions monthly.

## Implementation Plan Summary

Implementation should begin by confirming the cleaned dataset, top items, and A-class products. The next step is applying EOQ and reorder-point policies to A-class items, followed by staffing adjustments during shortage hours. Forecasting should then be added to weekly production planning, and all assumptions should be reviewed monthly.

## Limitations

- The public transaction dataset does not include real supplier cost, holding cost, lead time, staffing capacity, preparation time, or inventory balance data.
- EOQ, safety stock, reorder point, and staffing calculations depend on stated synthetic assumptions.
- Item records measure product demand; they are not identical to customer count or revenue.
- Moving averages are useful for short-term planning but do not explain special events or seasonality.
- Duplicate raw rows were detected but not removed because repeated item lines can represent multiple units of the same item in one transaction.

## Conclusion

The project provides a complete Operations Management analysis package using real/public bakery transaction data and clearly stated academic assumptions for unavailable internal variables. The findings support practical decisions in demand planning, inventory control, replenishment timing, capacity planning, and short-term forecasting. The analysis is suitable for a university report, presentation, appendix, and five-member viva defense.

## Five-Person Contribution Split

{md_table(["Member", "Registration Number", "Contribution"], contribution_rows)}
"""
    (REPORT_DIR / "final_results_summary.md").write_text(content, encoding="utf-8")


def write_report_tables(ctx):
    quality = ctx["quality"]
    top10 = ctx["top10"].copy()
    a_items = ctx["a_items"].copy()
    eoq = ctx["eoq"].copy()
    capacity_shortage = ctx["shortage_rows"].copy()
    if capacity_shortage.empty:
        capacity_shortage = pd.DataFrame([{"hour": "None", "hourly_demand": 0, "current_staff": 0, "required_staff": 0, "utilization_percentage": 0, "capacity_gap": 0}])

    content = f"""# Report Tables

## Team Members

{md_table(["Name", "Registration Number", "Primary Workstream"], [[name, reg, workstream] for name, reg, workstream in TEAM])}

## Dataset Summary

{md_table(["Metric", "Result"], dataset_summary_rows(ctx))}

## Data Quality Summary

{df_table(quality, headers=[column.replace("_", " ").title() for column in quality.columns])}

## Top 10 Items

{df_table(top10, ["rank", "item", "demand_count", "demand_percentage"], ["Rank", "Item", "Demand Count", "Demand Percentage"], formatters={"demand_count": comma, "demand_percentage": percent})}

## ABC Class Summary

{df_table(ctx["abc_summary"], ["abc_class", "number_of_items", "total_demand", "percentage_of_total_items", "percentage_of_total_demand"], ["ABC Class", "Number of Items", "Total Demand", "Percentage of Total Items", "Percentage of Total Demand"], formatters={"number_of_items": comma, "total_demand": comma, "percentage_of_total_items": percent, "percentage_of_total_demand": percent})}

## A-Class Item Table

{df_table(a_items, ["item", "demand_count", "demand_percentage", "cumulative_demand_percentage", "abc_class"], ["Item", "Demand Count", "Demand Percentage", "Cumulative Demand Percentage", "ABC Class"], formatters={"demand_count": comma, "demand_percentage": percent, "cumulative_demand_percentage": percent})}

## EOQ/ROP Table

{df_table(eoq, ["item", "demand_count", "average_daily_demand", "annual_demand", "eoq", "safety_stock", "reorder_point", "estimated_number_of_orders_per_year", "estimated_order_cycle_days"], ["Item", "Demand Count", "Average Daily Demand", "Annual Demand", "EOQ", "Safety Stock", "Reorder Point", "Estimated Orders/Year", "Estimated Order Cycle Days"], formatters={"demand_count": comma, "average_daily_demand": number, "annual_demand": number, "eoq": number, "safety_stock": number, "reorder_point": number, "estimated_number_of_orders_per_year": number, "estimated_order_cycle_days": number})}

## Capacity Summary

{df_table(capacity_shortage, ["hour", "hourly_demand", "current_staff", "required_staff", "utilization_percentage", "capacity_gap"], ["Shortage Hour", "Peak Hourly Demand", "Current Staff", "Required Staff", "Utilization", "Capacity Gap"], formatters={"hour": lambda v: v if str(v) == "None" else hour_label(v), "hourly_demand": comma, "current_staff": comma, "required_staff": comma, "utilization_percentage": percent, "capacity_gap": comma})}

## Forecast Accuracy Summary

{df_table(ctx["forecast_accuracy"], headers=[column.replace("_", " ").title() for column in ctx["forecast_accuracy"].columns], formatters={"mae_3_day_moving_average": number, "mape_3_day_moving_average": percent, "mae_7_day_moving_average": number, "mape_7_day_moving_average": percent})}

## Recommendation Matrix

{df_table(ctx["recommendations"], headers=[column.replace("_", " ").title() for column in ctx["recommendations"].columns])}

## Implementation Plan

{df_table(ctx["implementation"], headers=[column.replace("_", " ").title() for column in ctx["implementation"].columns])}

## Assumptions Table

{df_table(ctx["assumptions"], headers=[column.replace("_", " ").title() for column in ctx["assumptions"].columns], formatters={"unit_cost": number, "selling_price": number, "ordering_cost": number, "annual_holding_rate": number, "service_level": number, "z_score": number, "daily_demand_std": number})}
"""
    (REPORT_DIR / "report_tables.md").write_text(content, encoding="utf-8")


def qa_table(rows):
    return md_table(["Likely Viva Question", "Strong Answer"], rows)


def write_viva_defense_notes(ctx):
    demand = ctx["demand_metrics"]
    forecast = ctx["forecast_row"]
    a_items = ", ".join(ctx["a_items"]["item"].tolist())
    shortage_text = ctx["capacity_metrics"]["capacity_shortage_hours"]
    top5_text = ", ".join(ctx["top5_names"])

    content = f"""# Viva Defense Notes

## Shared Opening Line

Our project is titled **{PROJECT_TITLE}**. We used the Kaggle public bakery transaction dataset and applied demand analysis, ABC inventory classification, EOQ, reorder point, capacity planning, moving average forecasting, and recommendation planning. {ASSUMPTION_NOTE}

## Bushra Khan - 2022139

**Assigned workstream:** Demand Analysis

**60 to 90 second speaking script:**  
My part focuses on understanding bakery demand patterns from the cleaned transaction data. I analyzed demand by date, hour, weekday, product, month, period of day, and weekend status. The cleaned dataset contains {comma(ctx['quality_row']['cleaned_rows'])} item records across {comma(ctx['quality_row']['unique_transactions'])} transactions. The busiest date is {demand['busiest_date']}, the busiest hour is {hour_label(demand['busiest_hour'])}, and the busiest weekday is {demand['busiest_weekday']}. The top five products are {top5_text}, which together represent {percent(demand['top_5_demand_concentration_percent'])} of total item demand. This means demand is concentrated, so the bakery should prepare the most demanded items before peak periods and use hourly patterns to support staffing and production planning.

**Chart or table to show:** `outputs/charts/daily_demand_trend.png`, `outputs/charts/hourly_demand_pattern.png`, `outputs/charts/top_10_items.png`, and `outputs/top_10_items.csv`.

{qa_table([
        ["Why did you use item records as demand?", "The dataset records item lines, so item records directly represent product-level demand for production and inventory decisions."],
        ["What is the busiest hour?", f"The busiest hour is {hour_label(demand['busiest_hour'])}, with {comma(demand['busiest_hour_demand'])} item records across the dataset."],
        ["Which products are most important in demand analysis?", f"The top five are {top5_text}."],
        ["Is demand stable or variable?", f"Demand is {str(demand['demand_stability_label']).lower()}, based on a coefficient of variation of {number(demand['daily_demand_coefficient_of_variation'], 3)}."],
        ["How can managers use hourly demand?", "They can schedule staff, prepare high-demand items earlier, and avoid shortages during peak periods."],
    ])}

**Difficult question:** Why did you not remove duplicate rows?  
**Best answer:** Duplicate item lines can represent multiple units of the same item in one transaction. Since the dataset is line-item demand data, removing duplicates would understate real product demand.

## Mariam - 2022208

**Assigned workstream:** ABC Analysis

**60 to 90 second speaking script:**  
My section classifies products using ABC analysis. I ranked all items by demand count, calculated each item's demand percentage, and then calculated cumulative demand percentage. A-class items are the products up to the 80 percent cumulative demand threshold. In our results, there are {comma(ctx['abc_summary'].loc[ctx['abc_summary']['abc_class'] == 'A', 'number_of_items'].iloc[0])} A-class items, which are {a_items}. These items represent only {percent(ctx['abc_summary'].loc[ctx['abc_summary']['abc_class'] == 'A', 'percentage_of_total_items'].iloc[0])} of the item list but contribute {percent(ctx['abc_summary'].loc[ctx['abc_summary']['abc_class'] == 'A', 'percentage_of_total_demand'].iloc[0])} of demand. Operationally, A items need strict control, B items need regular review, and C items can be managed with simpler controls or promotions.

**Chart or table to show:** `outputs/charts/abc_pareto_chart.png`, `outputs/abc_classification.csv`, and `outputs/abc_summary_by_class.csv`.

{qa_table([
        ["What is ABC analysis?", "ABC analysis classifies items by importance so management can focus attention on products that drive most demand."],
        ["What rule did you use?", "A items are up to 80 percent cumulative demand, B items are above 80 and up to 95 percent, and C items are above 95 percent."],
        ["Which items are A-class?", a_items],
        ["Why is ABC based on demand rather than profit?", "The public dataset provides transactions and items, but it does not provide real unit profit or margin data."],
        ["How should C items be managed?", "They should be reviewed for reduction, bundling, promotion, or less frequent replenishment because they contribute little demand."],
    ])}

**Difficult question:** If ABC usually uses annual consumption value, why did you use demand count?  
**Best answer:** Annual consumption value needs real unit cost or value by item. The public dataset does not include that information, so demand count is the most defensible real-data basis for this academic analysis.

## Muhammad Arsal - 2022350

**Assigned workstream:** EOQ and Reorder Point

**60 to 90 second speaking script:**  
My section converts A-class demand into inventory planning decisions. I used A-class items because they represent the majority of demand. Since the public dataset does not include supplier cost, ordering cost, holding cost, lead time, service level, or internal inventory records, I used clearly stated synthetic assumptions for academic OM calculations. EOQ estimates the order quantity that balances ordering and holding costs. Safety stock protects against demand variation during lead time, and reorder point tells the bakery when to reorder. In our output, {ctx['highest_eoq']['item']} has the highest EOQ at {number(ctx['highest_eoq']['eoq'])} units, while {ctx['highest_rop']['item']} has the highest reorder point at {number(ctx['highest_rop']['reorder_point'])} units.

**Chart or table to show:** `outputs/eoq_reorder_point.csv`, `data/synthetic_operational_assumptions.csv`, `outputs/charts/eoq_by_item.png`, and `outputs/charts/reorder_point_by_item.png`.

{qa_table([
        ["What is the EOQ formula?", "EOQ equals the square root of (2 x annual demand x ordering cost) divided by annual holding cost per unit."],
        ["What is safety stock?", "Safety stock is extra inventory kept to reduce stockout risk during lead time demand variation."],
        ["What is reorder point?", "Reorder point is expected demand during lead time plus safety stock."],
        ["Why are assumptions necessary?", ASSUMPTION_NOTE],
        ["Why only A-class items?", "A-class items drive most demand, so applying tighter inventory control there gives the greatest operational benefit."],
    ])}

**Difficult question:** Are the EOQ results exact recommendations for a real bakery?  
**Best answer:** They are academically valid OM calculations based on stated assumptions. A real bakery should replace the assumptions with actual supplier cost, lead time, waste, and storage data before final implementation.

## Rukh e Zahra - 2022508

**Assigned workstream:** Capacity Planning

**60 to 90 second speaking script:**  
My workstream evaluates whether current staffing capacity is enough during different hours of the day. I used item records as the capacity basis and assumed one staff member can handle 25 item records per hour. Normal hours have one staff member, while morning peak and lunch peak hours have two staff members. For each hour, I compared peak observed hourly demand with current capacity, calculated required staff, utilization, and capacity gaps. The highest observed hourly demand is {comma(ctx['capacity_metrics']['highest_hourly_demand'])} item records at {hour_label(ctx['capacity_metrics']['highest_demand_hour'])}. The capacity shortage hours are {shortage_text}. The recommendation is to use extra staff, cross-trained support, or batch preparation during those hours.

**Chart or table to show:** `outputs/capacity_plan.csv`, `outputs/capacity_summary.csv`, `outputs/charts/hourly_capacity_vs_demand.png`, and `outputs/charts/staff_required_by_hour.png`.

{qa_table([
        ["What capacity assumption was used?", "One staff member can handle 25 item records per hour."],
        ["What is utilization?", "Utilization is hourly demand divided by current hourly capacity, expressed as a percentage."],
        ["Which hours need attention?", f"The capacity shortage hours are {shortage_text}."],
        ["Why use item records?", "The project consistently measures product demand through item records, and the assumption explicitly states capacity in item records per hour."],
        ["How can batch preparation help?", "Preparing high-demand products before peak hours reduces service pressure and lowers stockout risk during busy periods."],
    ])}

**Difficult question:** Why compare peak hourly demand rather than average demand?  
**Best answer:** Capacity planning should protect service performance during busy periods. Average demand can hide peak-hour pressure, so peak observed hourly demand is more useful for staffing risk analysis.

## Zainab Bilal - 2022635

**Assigned workstream:** Forecasting and Final Recommendations

**60 to 90 second speaking script:**  
My section forecasts daily demand and connects all analysis findings into recommendations. I used 3-day and 7-day moving averages. The 3-day method reacts faster, while the 7-day method is smoother because it uses more past days. In our results, the {forecast['better_method']} performed better on MAPE. The 3-day MAE is {number(forecast['mae_3_day_moving_average'])}, and the 7-day MAE is {number(forecast['mae_7_day_moving_average'])}. Based on all findings, our recommendations are to prioritize A-class items, use EOQ and reorder points, add support during peak shortage hours, prepare top items before peaks, review C-class products, and update demand and assumptions regularly.

**Chart or table to show:** `outputs/forecast_accuracy_summary.csv`, `outputs/charts/forecast_comparison.png`, `outputs/recommendation_matrix.csv`, and `outputs/implementation_plan.csv`.

{qa_table([
        ["Why use moving averages?", "They are simple, transparent, easy to update, and suitable for short-term operational planning."],
        ["Which forecast is smoother?", "The 7-day moving average is smoother because it averages a longer period."],
        ["Which method performed better?", f"The {forecast['better_method']} performed better based on MAPE in this run."],
        ["How can managers use the forecast?", "They can set daily production, purchasing, and staffing plans using expected demand as a baseline."],
        ["What is the main limitation?", "Moving averages lag after sudden changes, so managers should adjust for holidays, closures, promotions, or special events."],
    ])}

**Difficult question:** MAPE is high. Does that make forecasting useless?  
**Best answer:** No. High MAPE shows demand variability and sensitivity to low-demand days, but the forecast still provides a transparent baseline. It should be combined with managerial judgment for special days.
"""
    (REPORT_DIR / "viva_defense_notes.md").write_text(content, encoding="utf-8")


def write_report_outline(ctx):
    content = f"""# Report Outline With Suggested Page Allocation

## 1. Title Page (1 page)

**Purpose:** Introduce the project, course context, team, and dataset.

**Tables/charts to include:** Team members table.

**Files to refer to:** `README.md`, `report_assets/report_tables.md`.

- Use the full project title: {PROJECT_TITLE}.
- Include all five names and registration numbers.
- Mention the Kaggle dataset source.
- State that this is an Operations Management analysis project.

## 2. Executive Summary (1 page)

**Purpose:** Summarize the problem, tools, key findings, and recommendations.

**Tables/charts to include:** Dataset summary and final recommendation summary.

**Files to refer to:** `report_assets/final_results_summary.md`.

- Mention {comma(ctx['quality_row']['cleaned_rows'])} cleaned item records.
- State top items: {", ".join(ctx['top5_names'])}.
- State A-class demand share and capacity shortage hours.
- Summarize the best moving average forecast.

## 3. Introduction (1 page)

**Purpose:** Explain why bakery operations are relevant to OM.

**Tables/charts to include:** None required; optional process flow.

**Files to refer to:** `PROJECT_CONTEXT.md`.

- Discuss demand, inventory, and capacity challenges in bakeries.
- Link the project to Operations Management concepts.
- Explain why transaction data is useful for demand analysis.
- Introduce the five analytical workstreams.

## 4. Problem Statement (0.5 page)

**Purpose:** Define the operational issue clearly.

**Tables/charts to include:** None.

**Files to refer to:** `report_assets/final_results_summary.md`.

- Demand varies by product, day, and hour.
- Stockouts can occur if high-demand products are not prioritized.
- Staff capacity can be mismatched during busy hours.
- Forecasting is needed for short-term production planning.

## 5. Objectives (0.5 page)

**Purpose:** Present measurable project objectives.

**Tables/charts to include:** Objective list.

**Files to refer to:** `README.md`.

- Analyze demand patterns.
- Classify inventory using ABC analysis.
- Calculate EOQ, safety stock, and reorder points.
- Assess capacity and forecast short-term demand.

## 6. Dataset Description (1 page)

**Purpose:** Describe raw data, source, structure, and cleaning results.

**Tables/charts to include:** Dataset summary and data quality summary.

**Files to refer to:** `data/bakery_sales_raw.csv`, `data/bakery_sales_cleaned.csv`, `outputs/data_quality_summary.csv`.

- Source: {DATASET_SOURCE}.
- Raw rows: {comma(ctx['quality_row']['raw_rows'])}.
- Cleaned rows: {comma(ctx['quality_row']['cleaned_rows'])}.
- Date range: {ctx['quality_row']['start_date']} to {ctx['quality_row']['end_date']}.
- Explain why duplicate item lines were preserved.

## 7. Assumptions (1 page)

**Purpose:** Separate real/public data from academic assumptions.

**Tables/charts to include:** Assumptions table.

**Files to refer to:** `data/synthetic_operational_assumptions.csv`.

- Use this wording: "{ASSUMPTION_NOTE}"
- Explain cost, lead time, service level, and capacity assumptions.
- State that assumptions are item-specific.
- Explain that real company records should replace assumptions if available.

## 8. Methodology (1 page)

**Purpose:** Explain the analytical sequence.

**Tables/charts to include:** Methodology flow list.

**Files to refer to:** `analysis/run_all.py`.

- Clean data first, then analyze demand.
- Use item demand for ABC analysis.
- Use A-class items for EOQ and ROP.
- Use hourly demand for capacity planning.
- Use moving averages for forecasting.

## 9. Demand Analysis (2 pages)

**Purpose:** Identify demand patterns and peak periods.

**Tables/charts to include:** Daily demand, hourly demand, weekday demand, top 10 items, period of day, weekend vs weekday.

**Files to refer to:** `outputs/demand_summary.csv`, `outputs/charts/daily_demand_trend.png`, `outputs/charts/hourly_demand_pattern.png`.

- Busiest date: {ctx['demand_metrics']['busiest_date']}.
- Busiest hour: {hour_label(ctx['demand_metrics']['busiest_hour'])}.
- Busiest weekday: {ctx['demand_metrics']['busiest_weekday']}.
- Top five demand concentration: {percent(ctx['demand_metrics']['top_5_demand_concentration_percent'])}.
- Demand is {str(ctx['demand_metrics']['demand_stability_label']).lower()}.

## 10. ABC Analysis (1.5 pages)

**Purpose:** Prioritize products by demand importance.

**Tables/charts to include:** ABC classification, ABC class summary, Pareto chart.

**Files to refer to:** `outputs/abc_classification.csv`, `outputs/abc_summary_by_class.csv`, `outputs/charts/abc_pareto_chart.png`.

- Explain A, B, and C thresholds.
- List A-class items.
- State A-class demand share.
- Explain operational control differences.

## 11. EOQ and Reorder Point (2 pages)

**Purpose:** Recommend order quantity and reorder timing for A-class items.

**Tables/charts to include:** EOQ/ROP table, EOQ chart, reorder point chart, safety stock chart.

**Files to refer to:** `outputs/eoq_reorder_point.csv`, `data/synthetic_operational_assumptions.csv`.

- Present EOQ formula.
- Present safety stock formula.
- Present reorder point formula.
- Discuss highest EOQ and highest reorder point items.
- Explain why assumptions are necessary.

## 12. Capacity Planning (1.5 pages)

**Purpose:** Evaluate hourly staffing adequacy.

**Tables/charts to include:** Capacity plan, capacity summary, capacity vs demand chart, staff required chart.

**Files to refer to:** `outputs/capacity_plan.csv`, `outputs/capacity_summary.csv`.

- State item-record capacity basis.
- Explain 25 item records per staff per hour assumption.
- Identify shortage hours: {ctx['capacity_metrics']['capacity_shortage_hours']}.
- Recommend staffing and preparation changes.

## 13. Forecasting (1.5 pages)

**Purpose:** Estimate short-term daily demand.

**Tables/charts to include:** Forecast results, forecast accuracy summary, forecast comparison chart.

**Files to refer to:** `outputs/forecast_results.csv`, `outputs/forecast_accuracy_summary.csv`.

- Compare 3-day and 7-day moving averages.
- Explain which method is smoother.
- State which method performed better.
- Explain how managers use forecasts for production planning.

## 14. Key Findings (1 page)

**Purpose:** Pull major results together.

**Tables/charts to include:** Summary bullet table.

**Files to refer to:** `report_assets/final_results_summary.md`.

- Demand is concentrated in a few items.
- A-class products need daily control.
- EOQ/ROP provide replenishment discipline.
- Capacity shortage hours need staffing or preparation support.
- Moving average forecasts support weekly planning.

## 15. Recommendations (1 page)

**Purpose:** Convert analysis into action.

**Tables/charts to include:** Recommendation matrix.

**Files to refer to:** `outputs/recommendation_matrix.csv`.

- Prioritize A items.
- Apply EOQ/ROP policies.
- Increase peak-hour capacity.
- Review C items.
- Update assumptions and demand weekly/monthly.

## 16. Implementation Plan (1 page)

**Purpose:** Show how recommendations can be applied.

**Tables/charts to include:** Implementation plan.

**Files to refer to:** `outputs/implementation_plan.csv`.

- Week 1 confirms demand and ABC results.
- Week 2 applies EOQ/ROP and staffing changes.
- Week 3 onward uses forecasts.
- Monthly reviews update assumptions.

## 17. Limitations (0.5 page)

**Purpose:** Keep claims academically honest.

**Tables/charts to include:** None.

**Files to refer to:** `report_assets/final_results_summary.md`.

- Internal cost and capacity data are not in the public dataset.
- Assumptions are synthetic.
- Forecasting is simple and short-term.
- Item records are not revenue or profit.

## 18. Conclusion (0.5 page)

**Purpose:** Close with the overall OM value.

**Tables/charts to include:** None.

**Files to refer to:** `report_assets/final_results_summary.md`.

- Reconnect findings to demand, inventory, capacity, and forecasting.
- Emphasize practical recommendations.
- Mention that the project is ready for report, slides, appendix, and viva.
- State that real internal data can improve future accuracy.

## 19. Appendix (as needed)

**Purpose:** Provide evidence, formulas, tables, and charts.

**Tables/charts to include:** All CSV tables and chart PNGs.

**Files to refer to:** `outputs/`, `outputs/charts/`, `data/`.

- Include raw and cleaned data samples.
- Include data quality summary.
- Include formulas for EOQ, safety stock, reorder point, MAE, and MAPE.
- Include assumptions table.
- Include all generated charts.
"""
    (REPORT_DIR / "report_outline.md").write_text(content, encoding="utf-8")


def write_presentation_outline(ctx):
    demand = ctx["demand_metrics"]
    forecast = ctx["forecast_row"]
    slides = [
        ("1. Title and Team", "Project title, team members, and workstreams.", "Team members table", "All members", "Open by introducing the bakery operations topic, the five team members, and the fact that the project applies OM tools to transaction data."),
        ("2. Project Background", "Bakery demand varies by product and time; OM tools help reduce stockouts and capacity problems.", "Optional dataset summary table", "Bushra Khan", "Explain why bakery operations are a strong OM case: products are perishable, demand peaks by hour, and staffing must match customer flow."),
        ("3. Problem Statement and Objectives", "Demand variation, inventory prioritization, reorder timing, capacity pressure, and forecasting need structured analysis.", "Objectives list", "Bushra Khan", "State the problem clearly and list the six objectives: demand analysis, ABC, EOQ/ROP, capacity planning, forecasting, and recommendations."),
        ("4. Dataset and Assumptions", f"Raw rows: {comma(ctx['quality_row']['raw_rows'])}; cleaned rows: {comma(ctx['quality_row']['cleaned_rows'])}; source is Kaggle.", "Data quality summary", "Mariam", f"Describe the dataset fields and cleaning. Say exactly: {ASSUMPTION_NOTE}"),
        ("5. Methodology", "Clean data, analyze demand, classify ABC, calculate EOQ/ROP, plan capacity, forecast, recommend.", "Methodology flow", "Mariam", "Walk through the pipeline order and connect each method to a practical bakery decision."),
        ("6. Demand Analysis", f"Busiest hour is {hour_label(demand['busiest_hour'])}; top five items are {', '.join(ctx['top5_names'])}.", "Hourly demand and top 10 items charts", "Bushra Khan", "Highlight peak hours, top products, demand concentration, and why preparation should happen before peak periods."),
        ("7. ABC Analysis", f"A-class items: {', '.join(ctx['a_items']['item'].tolist())}.", "ABC Pareto chart", "Mariam", "Explain the 80/95 cumulative demand thresholds and why A items receive stricter control than B or C items."),
        ("8. EOQ and Reorder Point", f"Highest EOQ: {ctx['highest_eoq']['item']} at {number(ctx['highest_eoq']['eoq'])}; highest ROP: {ctx['highest_rop']['item']} at {number(ctx['highest_rop']['reorder_point'])}.", "EOQ and ROP charts", "Muhammad Arsal", "Explain the formulas and stress that cost, holding, lead time, and service-level variables are stated academic assumptions."),
        ("9. Capacity Planning", f"Shortage hours: {ctx['capacity_metrics']['capacity_shortage_hours']}.", "Capacity vs demand and staff required charts", "Rukh e Zahra", "Explain the 25 item-records-per-staff-hour assumption and recommend support during identified shortage hours."),
        ("10. Forecasting", f"Better method: {forecast['better_method']}; 7-day moving average is smoother.", "Forecast comparison chart", "Zainab Bilal", "Compare the 3-day and 7-day moving averages, mention MAE and MAPE, and explain how forecasts support production planning."),
        ("11. Recommendations and Implementation Plan", "Prioritize A items, use EOQ/ROP, add peak capacity, forecast weekly, review assumptions monthly.", "Recommendation matrix and implementation plan", "Zainab Bilal", "Show that recommendations are evidence-based and assign practical implementation phases and owners."),
        ("12. Conclusion and Q&A", "The package supports demand planning, inventory control, capacity planning, and short-term forecasting.", "Final key findings", "All members", "Close by summarizing the OM value of the project and invite questions. Each member should answer questions related to their workstream."),
    ]

    rows = []
    for title, points, visual, speaker, notes in slides:
        rows.append([title, points, visual, speaker, notes])

    content = f"""# 12-Slide Presentation Outline

{md_table(["Slide Title", "Main Points", "Chart/Table To Use", "Speaker", "30 To 45 Second Speaker Notes"], rows)}
"""
    (REPORT_DIR / "presentation_outline.md").write_text(content, encoding="utf-8")


def write_readme(ctx):
    content = f"""# {PROJECT_TITLE}

This university Operations Management project analyzes bakery transaction data for demand forecasting, inventory control, and capacity planning.

## Team Members

{md_table(["Name", "Registration Number", "Workstream"], [[name, reg, workstream] for name, reg, workstream in TEAM])}

## Dataset Source

- Source: {DATASET_SOURCE}
- Link: {DATASET_LINK}
- Raw data file: `data/bakery_sales_raw.csv`
- Expected columns: `Date`, `Time`, `Transaction`, `Item`

{ASSUMPTION_NOTE}

## How To Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the analysis pipeline from the project root:

```bash
python analysis/run_all.py
```

Generate report, presentation, viva, context, and quality-check assets:

```bash
python analysis/07_report_assets.py
```

## Folder Structure

```text
analysis/          Python scripts for data cleaning, analysis, forecasting, and recommendations
data/              Raw dataset, cleaned dataset, and synthetic operational assumptions
outputs/           CSV analysis outputs and final quality check
outputs/charts/    High-resolution chart PNG files
report_assets/     Report summary, tables, viva notes, outlines, and checklist
```

## Main Outputs

- `data/bakery_sales_cleaned.csv`
- `data/synthetic_operational_assumptions.csv`
- `outputs/data_quality_summary.csv`
- `outputs/daily_demand.csv`
- `outputs/hourly_demand.csv`
- `outputs/weekday_demand.csv`
- `outputs/item_demand.csv`
- `outputs/monthly_demand.csv`
- `outputs/period_of_day_demand.csv`
- `outputs/weekend_vs_weekday_demand.csv`
- `outputs/abc_classification.csv`
- `outputs/abc_summary_by_class.csv`
- `outputs/eoq_reorder_point.csv`
- `outputs/capacity_plan.csv`
- `outputs/capacity_summary.csv`
- `outputs/forecast_results.csv`
- `outputs/forecast_accuracy_summary.csv`
- `outputs/recommendation_matrix.csv`
- `outputs/implementation_plan.csv`
- `outputs/final_quality_check.csv`
- Charts in `outputs/charts/`
- Report assets in `report_assets/`

## OM Tools Used

1. Demand pattern analysis
2. ABC inventory classification
3. EOQ calculation
4. Reorder point and safety stock calculation
5. Capacity planning
6. Moving average forecasting
7. Recommendation matrix and implementation plan

## Five-Person Work Division

- Bushra Khan - Demand Analysis
- Mariam - ABC Analysis
- Muhammad Arsal - EOQ and Reorder Point
- Rukh e Zahra - Capacity Planning
- Zainab Bilal - Forecasting and Final Recommendations

## How To Replace The Dataset

Replace `data/bakery_sales_raw.csv` with another bakery transaction CSV using similar columns. The cleaning script supports common column-name variants such as `Date`, `date`, `Time`, `time`, `Transaction`, `TransactionNo`, `Transaction ID`, `transaction_id`, `Item`, `item`, and `Items`. Then rerun:

```bash
python analysis/run_all.py
python analysis/07_report_assets.py
```

The preparation script contains fallback sample-data generation only for testing when no raw file exists. For final submission, use the real/public dataset at `data/bakery_sales_raw.csv`.

## Limitations

- Public transaction data does not include internal cost, supplier, lead-time, staffing, preparation-time, waste, or inventory-balance records.
- EOQ, safety stock, reorder point, and staffing calculations depend on stated synthetic assumptions.
- Demand is measured by item records, not revenue or profit.
- Moving average forecasting is useful for short-term planning but does not model holidays, promotions, or special events.
"""
    (ROOT_DIR / "README.md").write_text(content, encoding="utf-8")


def write_context_files(ctx):
    content = f"""# Project Context

## Project Title

{PROJECT_TITLE}

## Team Members

{md_table(["Name", "Registration Number", "Workstream"], [[name, reg, workstream] for name, reg, workstream in TEAM])}

## Dataset

- Source: {DATASET_SOURCE}
- Link: {DATASET_LINK}
- Raw data: `data/bakery_sales_raw.csv`
- Cleaned data: `data/bakery_sales_cleaned.csv`
- Raw rows: {comma(ctx['quality_row']['raw_rows'])}
- Cleaned rows: {comma(ctx['quality_row']['cleaned_rows'])}
- Unique transactions: {comma(ctx['quality_row']['unique_transactions'])}
- Unique items: {comma(ctx['quality_row']['unique_items'])}
- Date range: {ctx['quality_row']['start_date']} to {ctx['quality_row']['end_date']}

## Core Framing

{ASSUMPTION_NOTE}

The project should not claim fieldwork or internal bakery data that was not collected. Demand analysis comes from real/public transaction records. EOQ, reorder point, safety stock, and staffing capacity use stated synthetic assumptions because those variables are not provided in the public dataset.

## OM Tools

- Demand pattern analysis
- ABC inventory classification
- EOQ
- Safety stock and reorder point
- Capacity planning
- 3-day and 7-day moving average forecasting
- Recommendation matrix and implementation plan

## Folder Structure

```text
analysis/
data/
outputs/
outputs/charts/
report_assets/
```

## Key Outputs

- `outputs/data_quality_summary.csv`
- `outputs/demand_summary.csv`
- `outputs/abc_classification.csv`
- `outputs/abc_summary_by_class.csv`
- `outputs/eoq_reorder_point.csv`
- `outputs/capacity_plan.csv`
- `outputs/forecast_results.csv`
- `outputs/forecast_accuracy_summary.csv`
- `outputs/recommendation_matrix.csv`
- `outputs/implementation_plan.csv`
- `outputs/final_quality_check.csv`
- `report_assets/final_results_summary.md`
- `report_assets/report_tables.md`
- `report_assets/viva_defense_notes.md`
- `report_assets/report_outline.md`
- `report_assets/presentation_outline.md`
- `report_assets/submission_checklist.md`

## Current Key Findings

- Busiest date: {ctx['demand_metrics']['busiest_date']}
- Busiest hour: {hour_label(ctx['demand_metrics']['busiest_hour'])}
- Top five items: {", ".join(ctx['top5_names'])}
- A-class items: {", ".join(ctx['a_items']['item'].tolist())}
- Highest EOQ item: {ctx['highest_eoq']['item']}
- Highest reorder point item: {ctx['highest_rop']['item']}
- Capacity shortage hours: {ctx['capacity_metrics']['capacity_shortage_hours']}
- Better forecast method: {ctx['forecast_row']['better_method']}

## Report Plan

Use `report_assets/report_outline.md` for the report structure. Include charts from `outputs/charts/` and tables from `report_assets/report_tables.md`.

## Presentation Plan

Use `report_assets/presentation_outline.md` for the 12-slide presentation. Each slide includes main points, chart/table references, speaker name, and 30 to 45 second notes.

## Viva Plan

Use `report_assets/viva_defense_notes.md`. Each member has a workstream, speaking script, chart/table reference, likely questions, strong answers, and one difficult question.

## Next Steps

- Copy key tables and charts into the written report.
- Build the PowerPoint using the 12-slide outline.
- Add formulas and assumptions in the appendix.
- Each member should rehearse the viva script and their workstream-specific questions.
- If real internal cost or staffing data becomes available, replace the synthetic assumptions and rerun the pipeline.
"""
    (ROOT_DIR / "PROJECT_CONTEXT.md").write_text(content, encoding="utf-8")
    (ROOT_DIR / "OM_Bakery_Project_Context.md").write_text(content, encoding="utf-8")


def write_tables_and_charts_summary(ctx):
    charts = sorted(path.name for path in CHART_DIR.glob("*.png"))
    chart_rows = [[chart] for chart in charts]
    content = f"""# Tables And Charts Summary

{ASSUMPTION_NOTE}

## Core Tables

- `outputs/data_quality_summary.csv`
- `outputs/daily_demand.csv`
- `outputs/hourly_demand.csv`
- `outputs/weekday_demand.csv`
- `outputs/item_demand.csv`
- `outputs/top_10_items.csv`
- `outputs/abc_classification.csv`
- `outputs/abc_summary_by_class.csv`
- `outputs/eoq_reorder_point.csv`
- `outputs/capacity_plan.csv`
- `outputs/forecast_results.csv`
- `outputs/forecast_accuracy_summary.csv`
- `outputs/recommendation_matrix.csv`
- `outputs/implementation_plan.csv`

## Charts

{md_table(["Chart File"], chart_rows)}

## Suggested Report Use

- Use demand charts in the Demand Analysis section.
- Use the Pareto chart in the ABC Analysis section.
- Use EOQ, reorder point, and safety stock charts in the Inventory Planning section.
- Use capacity charts in the Capacity Planning section.
- Use forecast charts in the Forecasting section.
- Use the recommendation and implementation tables in the final recommendation section.
"""
    (REPORT_DIR / "tables_and_charts_summary.md").write_text(content, encoding="utf-8")


def write_submission_checklist(ctx):
    content = f"""# Submission Checklist

## Files To Submit

- `README.md`
- `PROJECT_CONTEXT.md`
- `data/bakery_sales_raw.csv`
- `data/bakery_sales_cleaned.csv`
- `data/synthetic_operational_assumptions.csv`
- Full `outputs/` folder
- Full `outputs/charts/` folder
- Full `report_assets/` folder
- Written report document created from `report_assets/final_results_summary.md` and `report_assets/report_outline.md`
- PowerPoint created from `report_assets/presentation_outline.md`

## Files To Screenshot

- `outputs/data_quality_summary.csv`
- `outputs/top_10_items.csv`
- `outputs/abc_summary_by_class.csv`
- `outputs/eoq_reorder_point.csv`
- `outputs/capacity_plan.csv`
- `outputs/forecast_accuracy_summary.csv`
- `outputs/recommendation_matrix.csv`

## Charts To Include In Report

- `outputs/charts/daily_demand_trend.png`
- `outputs/charts/hourly_demand_pattern.png`
- `outputs/charts/weekday_demand.png`
- `outputs/charts/top_10_items.png`
- `outputs/charts/period_of_day_demand.png`
- `outputs/charts/weekend_vs_weekday_demand.png`
- `outputs/charts/abc_pareto_chart.png`
- `outputs/charts/eoq_by_item.png`
- `outputs/charts/reorder_point_by_item.png`
- `outputs/charts/safety_stock_by_item.png`
- `outputs/charts/hourly_capacity_vs_demand.png`
- `outputs/charts/hourly_capacity_gap.png`
- `outputs/charts/staff_required_by_hour.png`
- `outputs/charts/forecast_comparison.png`

## Appendix Items To Include

- Raw data first five rows from `outputs/raw_first_5_rows.csv`
- Missing values by column from `outputs/raw_missing_values_by_column.csv`
- Data quality summary
- Cleaned data sample
- Assumptions table
- EOQ formula: `sqrt((2 * D * S) / H)`
- Safety stock formula: `z_score * daily_demand_std * sqrt(lead_time_days)`
- Reorder point formula: `average_daily_demand * lead_time_days + safety_stock`
- Forecast error, MAE, and MAPE formulas

## Viva Preparation By Member

- Bushra Khan: rehearse demand findings, top items, busiest hour, and demand variability.
- Mariam: rehearse ABC thresholds, A/B/C item management, and Pareto interpretation.
- Muhammad Arsal: rehearse EOQ, safety stock, reorder point formulas, and assumption justification.
- Rukh e Zahra: rehearse capacity assumption, utilization, shortage hours, and staffing recommendations.
- Zainab Bilal: rehearse moving average forecasting, accuracy metrics, recommendations, and implementation plan.
"""
    (REPORT_DIR / "submission_checklist.md").write_text(content, encoding="utf-8")


def chart_quality_status(path):
    try:
        from PIL import Image

        with Image.open(path) as image:
            width, height = image.size
            dpi = image.info.get("dpi", (0, 0))[0]
        high_resolution = width >= 1800 and height >= 1200
        dpi_ok = dpi >= 250
        return high_resolution and dpi_ok, f"{width}x{height}px, dpi approx {dpi:.0f}"
    except Exception as exc:
        return path.exists() and path.stat().st_size > 80000, f"Resolution check fallback used: {exc}"


def write_final_quality_check():
    expected_csvs = [
        "outputs/raw_data_profile.csv",
        "outputs/raw_first_5_rows.csv",
        "outputs/raw_missing_values_by_column.csv",
        "outputs/data_quality_summary.csv",
        "outputs/demand_summary.csv",
        "outputs/daily_demand.csv",
        "outputs/hourly_demand.csv",
        "outputs/weekday_demand.csv",
        "outputs/item_demand.csv",
        "outputs/monthly_demand.csv",
        "outputs/period_of_day_demand.csv",
        "outputs/weekend_vs_weekday_demand.csv",
        "outputs/top_10_items.csv",
        "outputs/abc_classification.csv",
        "outputs/abc_summary_by_class.csv",
        "outputs/eoq_reorder_point.csv",
        "outputs/capacity_plan.csv",
        "outputs/capacity_summary.csv",
        "outputs/forecast_results.csv",
        "outputs/forecast_accuracy_summary.csv",
        "outputs/recommendation_matrix.csv",
        "outputs/implementation_plan.csv",
    ]
    expected_charts = [
        "daily_demand_trend.png",
        "hourly_demand_pattern.png",
        "weekday_demand.png",
        "top_10_items.png",
        "period_of_day_demand.png",
        "weekend_vs_weekday_demand.png",
        "abc_pareto_chart.png",
        "eoq_by_item.png",
        "reorder_point_by_item.png",
        "safety_stock_by_item.png",
        "hourly_capacity_vs_demand.png",
        "hourly_capacity_gap.png",
        "staff_required_by_hour.png",
        "daily_forecast_3_day_ma.png",
        "daily_forecast_7_day_ma.png",
        "forecast_comparison.png",
    ]
    expected_report_assets = [
        "report_assets/final_results_summary.md",
        "report_assets/report_tables.md",
        "report_assets/viva_defense_notes.md",
        "report_assets/report_outline.md",
        "report_assets/presentation_outline.md",
        "report_assets/tables_and_charts_summary.md",
        "report_assets/submission_checklist.md",
    ]

    rows = []
    rows.append(
        {
            "check_item": "data/bakery_sales_cleaned.csv exists",
            "status": "Pass" if (DATA_DIR / "bakery_sales_cleaned.csv").exists() else "Fail",
            "notes": "Cleaned data file generated from raw transaction data.",
        }
    )
    missing_csvs = [path for path in expected_csvs if not (ROOT_DIR / path).exists()]
    rows.append(
        {
            "check_item": "All output CSV files exist",
            "status": "Pass" if not missing_csvs else "Fail",
            "notes": "Missing: " + ", ".join(missing_csvs) if missing_csvs else f"{len(expected_csvs)} CSV outputs found.",
        }
    )
    missing_charts = [chart for chart in expected_charts if not (CHART_DIR / chart).exists()]
    rows.append(
        {
            "check_item": "All chart PNG files exist",
            "status": "Pass" if not missing_charts else "Fail",
            "notes": "Missing: " + ", ".join(missing_charts) if missing_charts else f"{len(expected_charts)} required charts found.",
        }
    )
    chart_notes = []
    chart_pass = True
    for chart in expected_charts:
        path = CHART_DIR / chart
        ok, note = chart_quality_status(path)
        chart_pass = chart_pass and ok
        chart_notes.append(f"{chart}: {note}")
    rows.append(
        {
            "check_item": "Charts are high-resolution",
            "status": "Pass" if chart_pass else "Review",
            "notes": "; ".join(chart_notes[:4]) + ("; ..." if len(chart_notes) > 4 else ""),
        }
    )
    missing_assets = [path for path in expected_report_assets if not (ROOT_DIR / path).exists()]
    rows.append(
        {
            "check_item": "All report asset markdown files exist",
            "status": "Pass" if not missing_assets else "Fail",
            "notes": "Missing: " + ", ".join(missing_assets) if missing_assets else f"{len(expected_report_assets)} report assets found.",
        }
    )
    final_summary = (REPORT_DIR / "final_results_summary.md").read_text(encoding="utf-8")
    rows.append(
        {
            "check_item": "final_results_summary.md includes actual numerical findings",
            "status": "Pass" if "20,507" in final_summary and "21,293" in final_summary else "Review",
            "notes": "Checked for raw and cleaned row counts.",
        }
    )
    report_tables = (REPORT_DIR / "report_tables.md").read_text(encoding="utf-8")
    rows.append(
        {
            "check_item": "report_tables.md includes real tables, not placeholders",
            "status": "Pass" if "| Coffee |" in report_tables and "placeholder" not in report_tables.lower() else "Review",
            "notes": "Checked for populated top-item and analysis tables.",
        }
    )
    viva = (REPORT_DIR / "viva_defense_notes.md").read_text(encoding="utf-8")
    missing_members = [name for name, _, _ in TEAM if name not in viva]
    rows.append(
        {
            "check_item": "viva_defense_notes.md includes all five team members",
            "status": "Pass" if not missing_members else "Fail",
            "notes": "Missing: " + ", ".join(missing_members) if missing_members else "All five members included.",
        }
    )
    readme = (ROOT_DIR / "README.md").read_text(encoding="utf-8")
    rows.append(
        {
            "check_item": "README.md mentions real data and synthetic assumptions clearly",
            "status": "Pass" if ASSUMPTION_NOTE in readme else "Fail",
            "notes": "Exact required assumption note checked.",
        }
    )

    pd.DataFrame(rows, columns=["check_item", "status", "notes"]).to_csv(OUTPUT_DIR / "final_quality_check.csv", index=False)


def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    ctx = load_context()
    write_final_results_summary(ctx)
    write_report_tables(ctx)
    write_viva_defense_notes(ctx)
    write_report_outline(ctx)
    write_presentation_outline(ctx)
    write_readme(ctx)
    write_context_files(ctx)
    write_tables_and_charts_summary(ctx)
    write_submission_checklist(ctx)
    write_final_quality_check()

    print("Report assets, README, project context, checklist, and final quality check created.")


if __name__ == "__main__":
    main()
