# Report Outline With Suggested Page Allocation

## 1. Title Page (1 page)

**Purpose:** Introduce the project, course context, team, and dataset.

**Tables/charts to include:** Team members table.

**Files to refer to:** `README.md`, `report_assets/report_tables.md`.

- Use the full project title: Inventory Planning and Demand Forecasting for a Bakery Using Public Transaction Data.
- Include all five names and registration numbers.
- Mention the Kaggle dataset source.
- State that this is an Operations Management project using two main OM tools.

## 2. Executive Summary (1 page)

**Purpose:** Summarize the problem, two main tools, key findings, and recommendation.

**Tables/charts to include:** Dataset summary and final recommendation summary.

**Files to refer to:** `report_assets/final_results_summary.md`.

- Mention 20,507 cleaned item records.
- State top items: Coffee, Bread, Tea, Cake, Pastry.
- State that the two main OM tools are Inventory Analysis and Forecasting.
- Use the main recommendation exactly as written in the summary.

## 3. Introduction (1 page)

**Purpose:** Explain why bakery inventory and demand forecasting are relevant to OM.

**Tables/charts to include:** None required; optional process flow.

**Files to refer to:** `PROJECT_CONTEXT.md`.

- Discuss perishable inventory, uncertain demand, and short-term production planning in bakeries.
- Link the project to Operations Management concepts.
- Explain why transaction data is useful for demand evidence.
- State that capacity planning is included only as supporting appendix analysis.

## 4. Problem Statement (0.5 page)

**Purpose:** Define the operational issue clearly.

**Tables/charts to include:** None.

**Files to refer to:** `report_assets/final_results_summary.md`.

- Demand varies by product, day, and hour.
- Stockouts can occur if high-demand products are not prioritized.
- Inefficient order quantities can increase cost or availability risk.
- Forecasting is needed for weekly production planning.

## 5. Objectives (0.5 page)

**Purpose:** Present measurable project objectives.

**Tables/charts to include:** Objective list.

**Files to refer to:** `README.md`.

- Prepare demand evidence from public transaction records.
- Apply Inventory Analysis through ABC classification, EOQ, safety stock, and reorder point.
- Apply Forecasting through 3-day and 7-day moving averages.
- Recommend an inventory and forecasting policy for the bakery.
- Keep capacity planning in the appendix/supporting analysis only.

## 6. Dataset Description (1 page)

**Purpose:** Describe raw data, source, structure, and cleaning results.

**Tables/charts to include:** Dataset summary and data quality summary.

**Files to refer to:** `data/bakery_sales_raw.csv`, `data/bakery_sales_cleaned.csv`, `outputs/data_quality_summary.csv`.

- Source: Kaggle Dataset: Transactions from a Bakery.
- Raw rows: 21,293.
- Cleaned rows: 20,507.
- Date range: 2016-10-30 to 2017-04-09.
- Explain why duplicate item lines were preserved.

## 7. Assumptions (1 page)

**Purpose:** Separate real/public data from academic assumptions.

**Tables/charts to include:** Assumptions table.

**Files to refer to:** `data/synthetic_operational_assumptions.csv`.

- Use this wording: "The transaction data is real/public, while internal cost and capacity variables are synthetic assumptions for academic Operations Management analysis because they are not included in the public dataset."
- Explain cost, lead time, service level, and demand-variation assumptions used in EOQ, safety stock, and reorder point calculations.
- Mention that capacity assumptions are used only in appendix/supporting analysis.
- Explain that real company records should replace assumptions if available.

## 8. Methodology (1 page)

**Purpose:** Explain the analytical sequence without presenting too many main OM tools.

**Tables/charts to include:** Methodology flow list.

**Files to refer to:** `analysis/run_all.py`.

- Clean data first and summarize demand patterns as input evidence.
- Use item demand for ABC analysis.
- Apply EOQ, safety stock, and reorder point to A-class items.
- Compare 3-day and 7-day moving average forecasts.
- Move capacity planning results to the appendix/supporting analysis.

## 9. Demand Evidence (1.5 pages)

**Purpose:** Identify demand patterns that support inventory and forecasting decisions.

**Tables/charts to include:** Daily demand, hourly demand, weekday demand, top 10 items, period of day, weekend vs weekday.

**Files to refer to:** `outputs/demand_summary.csv`, `outputs/charts/daily_demand_trend.png`, `outputs/charts/hourly_demand_pattern.png`.

- Busiest date: 2017-02-04.
- Busiest hour: 11:00.
- Busiest weekday: Saturday.
- Top five demand concentration: 59.06%.
- Demand is moderately variable.

## 10. Main OM Tool 1: Inventory Analysis - ABC Classification (1.5 pages)

**Purpose:** Prioritize products by demand importance.

**Tables/charts to include:** ABC classification, ABC class summary, Pareto chart.

**Files to refer to:** `outputs/abc_classification.csv`, `outputs/abc_summary_by_class.csv`, `outputs/charts/abc_pareto_chart.png`.

- Explain A, B, and C thresholds.
- List A-class items.
- State A-class demand share.
- Explain daily control for A items, weekly review for B items, and simpler review for C items.

## 11. Main OM Tool 1: Inventory Analysis - EOQ, Safety Stock, and Reorder Point (2 pages)

**Purpose:** Recommend order quantity and reorder timing for A-class items.

**Tables/charts to include:** EOQ/ROP table, EOQ chart, reorder point chart, safety stock chart.

**Files to refer to:** `outputs/eoq_reorder_point.csv`, `data/synthetic_operational_assumptions.csv`.

- Present EOQ formula.
- Present safety stock formula.
- Present reorder point formula.
- Discuss highest EOQ and highest reorder point items.
- Explain why assumptions are necessary.

## 12. Main OM Tool 2: Forecasting (1.5 pages)

**Purpose:** Estimate short-term daily demand for production planning.

**Tables/charts to include:** Forecast results, forecast accuracy summary, forecast comparison chart.

**Files to refer to:** `outputs/forecast_results.csv`, `outputs/forecast_accuracy_summary.csv`.

- Compare 3-day and 7-day moving averages.
- Explain which method is smoother.
- State that the 7-day moving average performed better in this run.
- Explain how managers use forecasts for weekly production planning.

## 13. Key Findings (1 page)

**Purpose:** Pull major results together around the two main OM tools.

**Tables/charts to include:** Summary bullet table.

**Files to refer to:** `report_assets/final_results_summary.md`.

- Demand is concentrated in a few items.
- A-class products need daily control.
- EOQ, safety stock, and reorder points provide replenishment discipline.
- The 7-day moving average is the better forecasting baseline.
- Capacity findings are supporting appendix evidence only.

## 14. Recommendations (1 page)

**Purpose:** Convert analysis into action.

**Tables/charts to include:** Recommendation matrix.

**Files to refer to:** `outputs/recommendation_matrix.csv`.

- Use this main recommendation: The bakery should implement a priority inventory policy for A-class items, especially Coffee, Bread, Tea, Cake, and Pastry, using ABC classification with EOQ and reorder-point triggers, supported by a 7-day moving average forecast for weekly production planning.
- Prioritize A items.
- Apply EOQ, safety stock, and reorder point policies.
- Use the 7-day moving average for weekly production planning.
- Review C items.
- Update assumptions and demand weekly/monthly.

## 15. Implementation Plan (1 page)

**Purpose:** Show how recommendations can be applied.

**Tables/charts to include:** Implementation plan.

**Files to refer to:** `outputs/implementation_plan.csv`.

- Week 1 confirms demand evidence and ABC results.
- Week 2 applies EOQ, safety stock, and reorder point policies.
- Week 3 onward uses the 7-day moving average forecast.
- Monthly reviews update assumptions.
- Any staffing actions from capacity planning should be placed in the appendix as supporting suggestions.

## 16. Supporting Appendix Analysis: Capacity Planning (1 page or appendix)

**Purpose:** Keep capacity planning available without presenting it as a main OM tool.

**Tables/charts to include:** Capacity plan, capacity summary, capacity vs demand chart, staff required chart.

**Files to refer to:** `outputs/capacity_plan.csv`, `outputs/capacity_summary.csv`.

- State clearly that capacity planning is supporting appendix analysis only.
- State item-record capacity basis.
- Explain 25 item records per staff per hour assumption.
- Identify shortage hours: 10:00, 11:00, 12:00, 15:00, 16:00, 19:00.
- Mention staffing and preparation suggestions as secondary support, not the main recommendation.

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

- Reconnect findings to inventory planning and demand forecasting.
- Emphasize practical recommendations.
- Mention that capacity planning remains in the appendix only.
- State that real internal data can improve future accuracy.

## 19. Appendix (as needed)

**Purpose:** Provide evidence, formulas, supporting analysis, tables, and charts.

**Tables/charts to include:** All CSV tables and chart PNGs.

**Files to refer to:** `outputs/`, `outputs/charts/`, `data/`.

- Include raw and cleaned data samples.
- Include data quality summary.
- Include formulas for EOQ, safety stock, reorder point, MAE, and MAPE.
- Include assumptions table.
- Include capacity planning outputs as supporting analysis.
- Include all generated charts.
