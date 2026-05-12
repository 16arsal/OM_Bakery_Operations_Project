# Inventory Planning and Demand Forecasting for a Bakery Using Public Transaction Data

This university Operations Management project analyzes public bakery transaction data using two main OM tools:

1. **Inventory Analysis**: ABC classification, EOQ, safety stock, and reorder point.
2. **Forecasting**: 3-day and 7-day moving average demand forecasting.

Capacity planning outputs are retained as supporting appendix analysis only. They are not presented as a main OM tool.

## Team Members

| Name | Registration Number | Contribution Area |
| --- | --- | --- |
| Bushra Khan | 2022139 | Demand Data and Pattern Summary |
| Mariam | 2022208 | ABC Classification |
| Muhammad Arsal | 2022350 | EOQ, Safety Stock, and Reorder Point |
| Rukh e Zahra | 2022508 | Supporting Capacity Appendix |
| Zainab Bilal | 2022635 | Forecasting and Final Recommendations |

## Dataset Source

- Source: Kaggle Dataset: Transactions from a Bakery
- Link: https://www.kaggle.com/datasets/sulmansarwar/transactions-from-a-bakery
- Raw data file: `data/bakery_sales_raw.csv`
- Expected columns: `Date`, `Time`, `Transaction`, `Item`

The transaction data is real/public, while internal cost and capacity variables are synthetic assumptions for academic Operations Management analysis because they are not included in the public dataset.

## Main Recommendation

The bakery should implement a priority inventory policy for A-class items, especially Coffee, Bread, Tea, Cake, and Pastry, using ABC classification with EOQ and reorder-point triggers, supported by a 7-day moving average forecast for weekly production planning.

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
analysis/          Python scripts for data cleaning, inventory analysis, forecasting, and supporting analysis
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
- `outputs/forecast_results.csv`
- `outputs/forecast_accuracy_summary.csv`
- `outputs/recommendation_matrix.csv`
- `outputs/implementation_plan.csv`
- `outputs/final_quality_check.csv`
- Charts in `outputs/charts/`
- Report assets in `report_assets/`

Supporting appendix outputs:

- `outputs/capacity_plan.csv`
- `outputs/capacity_summary.csv`

## OM Tools Used

1. **Inventory Analysis**
   - ABC inventory classification
   - EOQ calculation
   - Safety stock calculation
   - Reorder point calculation
2. **Forecasting**
   - 3-day moving average demand forecasting
   - 7-day moving average demand forecasting

Demand summaries are used as input evidence for these two tools. Capacity planning is included only as supporting appendix analysis.

## Five-Person Work Division

- Bushra Khan - Demand Data and Pattern Summary
- Mariam - ABC Classification
- Muhammad Arsal - EOQ, Safety Stock, and Reorder Point
- Rukh e Zahra - Supporting Capacity Appendix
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
- EOQ, safety stock, reorder point, and supporting staffing calculations depend on stated synthetic assumptions.
- Demand is measured by item records, not revenue or profit.
- Moving average forecasting is useful for short-term planning but does not model holidays, promotions, or special events.
