# Final Results Summary

## Project Title

**Inventory Planning and Demand Forecasting for a Bakery Using Public Transaction Data**

## Team Members

| Name | Registration Number | Contribution Area |
| --- | --- | --- |
| Bushra Khan | 2022139 | Demand Data and Pattern Summary |
| Mariam | 2022208 | ABC Classification |
| Muhammad Arsal | 2022350 | EOQ, Safety Stock, and Reorder Point |
| Rukh e Zahra | 2022508 | Supporting Capacity Appendix |
| Zainab Bilal | 2022635 | Forecasting and Final Recommendations |

## Dataset Source

The project uses **Kaggle Dataset: Transactions from a Bakery** from Kaggle: https://www.kaggle.com/datasets/sulmansarwar/transactions-from-a-bakery

The transaction data is real/public, while internal cost and capacity variables are synthetic assumptions for academic Operations Management analysis because they are not included in the public dataset.

## Project Framing

This project is intentionally framed around **two main OM tools only**:

1. **Inventory Analysis**: ABC classification, EOQ, safety stock, and reorder point.
2. **Forecasting**: 3-day and 7-day moving average demand forecasting.

Demand pattern summaries are used as input evidence for the two tools. Capacity planning outputs are retained only as supporting appendix analysis and should not be presented as a third main OM tool.

## Executive Summary

This project applies two Operations Management tools to real/public bakery transaction records: inventory analysis and forecasting. The cleaned dataset contains 20,507 item records, 9,465 unique transactions, and 94 unique products across 2016-10-30 to 2017-04-09. Demand is moderately variable, with the busiest date on 2017-02-04 and the busiest hour at 11:00. The top five items are Coffee, Bread, Tea, Cake, Pastry, which together account for 59.06% of item demand.

The inventory analysis shows that A-class products require strict control, and EOQ plus reorder-point rules should focus on the highest-demand items. Forecasting results show that the 7-day moving average produced the lower MAPE in this run and is the better baseline for weekly production planning.

## Main Recommendation

The bakery should implement a priority inventory policy for A-class items, especially Coffee, Bread, Tea, Cake, and Pastry, using ABC classification with EOQ and reorder-point triggers, supported by a 7-day moving average forecast for weekly production planning.

## Problem Statement

The bakery faces variation in product demand across items, hours, weekdays, and months. Without structured planning, this can lead to stockouts of high-demand products, over-attention to low-demand products, inefficient order quantities, and weak short-term production planning.

## Objectives

- Prepare and summarize demand evidence from public transaction data.
- Classify products using ABC inventory analysis.
- Calculate EOQ, safety stock, and reorder points for A-class items.
- Forecast short-term daily demand using 3-day and 7-day moving averages.
- Convert inventory analysis and forecasting findings into a practical recommendation and implementation plan.

## Dataset Summary

| Metric | Result |
| --- | --- |
| Dataset source | Kaggle Dataset: Transactions from a Bakery (https://www.kaggle.com/datasets/sulmansarwar/transactions-from-a-bakery) |
| Raw row count | 21,293 |
| Cleaned item records | 20,507 |
| Rows removed during cleaning | 786 |
| Unique transactions | 9,465 |
| Unique items | 94 |
| Date range | 2016-10-30 to 2017-04-09 |
| Busiest date | 2017-02-04 with 292 item records |
| Busiest hour | 11:00 with 3,102 item records |
| Busiest weekday | Saturday with 4,605 item records |
| Demand variability | Moderately variable |

## Methodology Summary

The dataset was cleaned by standardizing item names, parsing date and time fields, creating datetime-based variables, and removing non-product entries. Demand summaries used item records as the demand unit. The first main OM tool, inventory analysis, used ABC classification and then applied EOQ, safety stock, and reorder point calculations to A-class items using synthetic cost, holding, lead-time, service-level, and demand-variation assumptions. The second main OM tool, forecasting, compared 3-day and 7-day moving average methods.

## Demand Evidence

- Total cleaned demand: 20,507 item records.
- Busiest date: 2017-02-04 with 292 item records.
- Busiest hour: 11:00 with 3,102 item records across the full dataset.
- Busiest weekday: Saturday with 4,605 item records.
- Peak period of day: Lunch Peak with 8,111 item records.
- Demand appears moderately variable based on a daily coefficient of variation of 0.349.
- The higher average daily demand occurs on Weekend days at 167.39 item records per day.

## Main OM Tool 1: Inventory Analysis Findings

ABC analysis identified 13 A-class items, representing 13.83% of unique items and 78.61% of total demand. The A-class items are: Coffee, Bread, Tea, Cake, Pastry, Sandwich, Medialuna, Hot Chocolate, Cookies, Brownie, Farm House, Muffin, Juice. Operationally, these products should receive the most frequent review because a shortage in these items would affect most customer demand.

A-class items should be monitored daily, B-class items can be reviewed weekly, and C-class items can be reviewed less frequently or considered for bundling, promotion, or menu simplification.

EOQ and reorder point calculations were applied only to A-class items. Coffee has the highest EOQ at 2,034.88 units, while Bread has the highest reorder point at 65.06 units. Reorder points differ because demand, lead time, safety stock, z-score, and demand variability differ by item. These policies reduce stockout risk by triggering replenishment before inventory is fully depleted.

## Main OM Tool 2: Forecasting Findings

The 7-day moving average is smoother than the 3-day moving average because it uses a longer demand history. In this run, the 7-day moving average had lower forecast error, with 3-day MAE of 40.85, 3-day MAPE of 109.53%, 7-day MAE of 31.73, and 7-day MAPE of 102.97%. Moving average forecasting is suitable for short-term bakery planning because it is transparent, easy to update, and directly connected to recent demand.

## Supporting Appendix Analysis: Capacity Planning

Capacity planning is not a main OM tool in this project. It is included only as supporting appendix analysis. It uses item records as the capacity basis and assumes one staff member can handle 25 item records per hour. Normal hours have 1 staff member, while morning peak and lunch peak hours have 2 staff members. The highest observed hourly demand is 62 item records at 11:00. Capacity shortage hours are 10:00, 11:00, 12:00, 15:00, 16:00, 19:00.

## Overall Key Findings

- Demand is concentrated in a small group of products, especially Coffee and Bread.
- The top five items contribute 59.06% of total demand.
- A-class items represent a small share of items but the majority of demand.
- EOQ, safety stock, and reorder points provide a structured replenishment policy for priority items.
- The 7-day moving average is the better forecasting method in this run.
- Forecasting should be used as a baseline, with manual adjustment for holidays, events, weather, or promotions.

## Final Recommendations

- Implement a priority inventory policy for A-class items, especially Coffee, Bread, Tea, Cake, and Pastry.
- Use ABC classification to decide which products need the strictest inventory review.
- Set EOQ-based ordering policies for A-class items.
- Use reorder points and safety stock as replenishment triggers for high-demand items.
- Use the 7-day moving average forecast for weekly production planning.
- Review C-class items for possible reduction, bundling, or promotion.
- Track demand weekly and update assumptions monthly.

## Implementation Plan Summary

Implementation should begin by confirming the cleaned dataset, top items, and A-class products. The next step is applying EOQ, safety stock, and reorder-point policies to A-class items. Forecasting should then be added to weekly production planning, and all assumptions should be reviewed monthly.

## Limitations

- The public transaction dataset does not include real supplier cost, holding cost, lead time, or inventory balance data.
- EOQ, safety stock, and reorder point calculations depend on stated synthetic assumptions.
- Supporting Appendix Analysis for capacity planning depends on synthetic staffing-capacity assumptions because real staffing and preparation-time data are not available in the public dataset.
- Item records measure product demand; they are not identical to customer count or revenue.
- Moving averages are useful for short-term planning but do not explain special events or seasonality.
- Duplicate raw rows were detected but not removed because repeated item lines can represent multiple units of the same item in one transaction.

## Conclusion

The project provides a focused Operations Management analysis package using two main tools: inventory analysis and forecasting. Real/public bakery transaction data supports demand evidence, while clearly stated academic assumptions support calculations for unavailable internal variables. The findings support practical decisions in inventory prioritization, replenishment timing, and weekly production planning.

## Five-Person Contribution Split

| Member | Registration Number | Contribution |
| --- | --- | --- |
| Bushra Khan | 2022139 | Demand Data and Pattern Summary |
| Mariam | 2022208 | ABC Classification |
| Muhammad Arsal | 2022350 | EOQ, Safety Stock, and Reorder Point |
| Rukh e Zahra | 2022508 | Supporting Capacity Appendix |
| Zainab Bilal | 2022635 | Forecasting and Final Recommendations |
