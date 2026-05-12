# Submission Checklist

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
