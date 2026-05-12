# Project Context

## Project Title

Inventory Planning and Demand Forecasting for a Bakery Using Public Transaction Data

## Team Members

| Name | Registration Number | Contribution Area |
| --- | --- | --- |
| Bushra Khan | 2022139 | Demand Data and Pattern Summary |
| Mariam | 2022208 | ABC Classification |
| Muhammad Arsal | 2022350 | EOQ, Safety Stock, and Reorder Point |
| Rukh e Zahra | 2022508 | Supporting Capacity Appendix |
| Zainab Bilal | 2022635 | Forecasting and Final Recommendations |

## Dataset

- Source: Kaggle Dataset: Transactions from a Bakery
- Link: https://www.kaggle.com/datasets/sulmansarwar/transactions-from-a-bakery
- Raw data: `data/bakery_sales_raw.csv`
- Cleaned data: `data/bakery_sales_cleaned.csv`
- Raw rows: 21,293
- Cleaned rows: 20,507
- Unique transactions: 9,465
- Unique items: 94
- Date range: 2016-10-30 to 2017-04-09

## Core Framing

The transaction data is real/public, while internal cost and capacity variables are synthetic assumptions for academic Operations Management analysis because they are not included in the public dataset.

The project should not claim fieldwork or internal bakery data that was not collected. Demand analysis comes from real/public transaction records. EOQ, reorder point, safety stock, and supporting staffing capacity use stated synthetic assumptions because those variables are not provided in the public dataset.

The assignment is framed around **two main OM tools only**:

1. **Inventory Analysis**: ABC classification, EOQ, safety stock, and reorder point.
2. **Forecasting**: 3-day and 7-day moving average demand forecasting.

Capacity planning remains in the project only as supporting appendix analysis. It should not be described as a third main OM tool.

## Main Recommendation

The bakery should implement a priority inventory policy for A-class items, especially Coffee, Bread, Tea, Cake, and Pastry, using ABC classification with EOQ and reorder-point triggers, supported by a 7-day moving average forecast for weekly production planning.

## Folder Structure

```text
analysis/
data/
outputs/
outputs/charts/
report_assets/
```

## Key Outputs

Main analysis outputs:

- `outputs/data_quality_summary.csv`
- `outputs/demand_summary.csv`
- `outputs/abc_classification.csv`
- `outputs/abc_summary_by_class.csv`
- `outputs/eoq_reorder_point.csv`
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

Supporting appendix outputs:

- `outputs/capacity_plan.csv`
- `outputs/capacity_summary.csv`

## Current Key Findings

- Busiest date: 2017-02-04
- Busiest hour: 11:00
- Top five items: Coffee, Bread, Tea, Cake, Pastry
- A-class items: Coffee, Bread, Tea, Cake, Pastry, Sandwich, Medialuna, Hot Chocolate, Cookies, Brownie, Farm House, Muffin, Juice
- Highest EOQ item: Coffee
- Highest reorder point item: Bread
- Better forecast method: 7-day moving average
- Supporting appendix capacity finding: shortage hours are 10:00, 11:00, 12:00, 15:00, 16:00, 19:00

## Report Plan

Use `report_assets/report_outline.md` for the report structure. Present inventory analysis and forecasting as the two main OM tools. Include capacity planning only in the appendix or supporting analysis section.

## Presentation Plan

Use `report_assets/presentation_outline.md` for the 12-slide presentation. The slide deck should make clear that the project uses two main OM tools: inventory analysis and forecasting.

## Viva Plan

Use `report_assets/viva_defense_notes.md`. Each member has a contribution area, speaking script, chart/table reference, likely questions, strong answers, and one difficult question. Rukh e Zahra's capacity planning section should be defended as supporting appendix analysis only.

## Next Steps

- Copy key tables and charts into the written report.
- Build the PowerPoint using the 12-slide outline.
- Add formulas and assumptions in the appendix.
- Keep capacity planning outputs in the appendix/supporting analysis only.
- Each member should rehearse the viva script and their contribution-specific questions.
- If real internal cost or staffing data becomes available, replace the synthetic assumptions and rerun the pipeline.
