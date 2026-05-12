# Report Tables

## Project Framing

| Item | Updated Framing |
| --- | --- |
| Project title | Inventory Planning and Demand Forecasting for a Bakery Using Public Transaction Data |
| Main OM Tool 1 | Inventory Analysis: ABC classification, EOQ, safety stock, and reorder point |
| Main OM Tool 2 | Forecasting: 3-day and 7-day moving average demand forecasting |
| Supporting analysis only | Capacity planning |
| Main recommendation | The bakery should implement a priority inventory policy for A-class items, especially Coffee, Bread, Tea, Cake, and Pastry, using ABC classification with EOQ and reorder-point triggers, supported by a 7-day moving average forecast for weekly production planning. |

## Team Members

| Name | Registration Number | Contribution Area |
| --- | --- | --- |
| Bushra Khan | 2022139 | Demand Data and Pattern Summary |
| Mariam | 2022208 | ABC Classification |
| Muhammad Arsal | 2022350 | EOQ, Safety Stock, and Reorder Point |
| Rukh e Zahra | 2022508 | Supporting Capacity Appendix |
| Zainab Bilal | 2022635 | Forecasting and Final Recommendations |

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

## Data Quality Summary

| Raw Rows | Cleaned Rows | Rows Removed | Unique Transactions | Unique Items | Start Date | End Date | Missing Values Removed | Duplicate Rows Detected | Invalid Item Rows Removed | Invalid Datetime Rows Removed | Generated Sample Data |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 21293 | 20507 | 786 | 9465 | 94 | 2016-10-30 | 2017-04-09 | 0 | 1653 | 786 | 0 | False |

## Top 10 Items

| Rank | Item | Demand Count | Demand Percentage |
| --- | --- | --- | --- |
| 1 | Coffee | 5,471 | 26.68% |
| 2 | Bread | 3,325 | 16.21% |
| 3 | Tea | 1,435 | 7.00% |
| 4 | Cake | 1,025 | 5.00% |
| 5 | Pastry | 856 | 4.17% |
| 6 | Sandwich | 771 | 3.76% |
| 7 | Medialuna | 616 | 3.00% |
| 8 | Hot Chocolate | 590 | 2.88% |
| 9 | Cookies | 540 | 2.63% |
| 10 | Brownie | 379 | 1.85% |

## ABC Class Summary

| ABC Class | Number of Items | Total Demand | Percentage of Total Items | Percentage of Total Demand |
| --- | --- | --- | --- | --- |
| A | 13 | 16,121 | 13.83% | 78.61% |
| B | 16 | 3,280 | 17.02% | 15.99% |
| C | 65 | 1,106 | 69.15% | 5.39% |

## A-Class Item Table

| Item | Demand Count | Demand Percentage | Cumulative Demand Percentage | ABC Class |
| --- | --- | --- | --- | --- |
| Coffee | 5,471 | 26.68% | 26.68% | A |
| Bread | 3,325 | 16.21% | 42.89% | A |
| Tea | 1,435 | 7.00% | 49.89% | A |
| Cake | 1,025 | 5.00% | 54.89% | A |
| Pastry | 856 | 4.17% | 59.06% | A |
| Sandwich | 771 | 3.76% | 62.82% | A |
| Medialuna | 616 | 3.00% | 65.83% | A |
| Hot Chocolate | 590 | 2.88% | 68.70% | A |
| Cookies | 540 | 2.63% | 71.34% | A |
| Brownie | 379 | 1.85% | 73.18% | A |
| Farm House | 374 | 1.82% | 75.01% | A |
| Muffin | 370 | 1.80% | 76.81% | A |
| Juice | 369 | 1.80% | 78.61% | A |

## EOQ/ROP Table

| Item | Demand Count | Average Daily Demand | Annual Demand | EOQ | Safety Stock | Reorder Point | Estimated Orders/Year | Estimated Order Cycle Days |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coffee | 5,471 | 34.41 | 12,559.21 | 2,034.88 | 21.49 | 55.90 | 6.17 | 59.14 |
| Tea | 1,435 | 9.03 | 3,294.18 | 1,407.62 | 7.80 | 16.83 | 2.34 | 155.97 |
| Bread | 3,325 | 20.91 | 7,632.86 | 1,396.47 | 23.24 | 65.06 | 5.47 | 66.78 |
| Pastry | 856 | 5.38 | 1,965.03 | 774.06 | 9.54 | 20.31 | 2.54 | 143.78 |
| Cookies | 540 | 3.40 | 1,239.62 | 630.72 | 6.32 | 13.12 | 1.97 | 185.71 |
| Hot Chocolate | 590 | 3.71 | 1,354.40 | 605.12 | 4.90 | 8.61 | 2.24 | 163.08 |
| Medialuna | 616 | 3.87 | 1,414.09 | 558.82 | 8.28 | 16.03 | 2.53 | 144.24 |
| Brownie | 379 | 2.38 | 870.03 | 522.23 | 9.47 | 14.24 | 1.67 | 219.09 |
| Cake | 1,025 | 6.45 | 2,352.99 | 444.19 | 16.15 | 35.49 | 5.30 | 68.90 |
| Sandwich | 771 | 4.85 | 1,769.91 | 436.58 | 9.97 | 24.52 | 4.05 | 90.03 |
| Farm House | 374 | 2.35 | 858.55 | 430.02 | 6.69 | 13.74 | 2.00 | 182.82 |
| Muffin | 370 | 2.33 | 849.37 | 392.61 | 8.68 | 13.33 | 2.16 | 168.72 |
| Juice | 369 | 2.32 | 847.08 | 388.78 | 2.79 | 5.11 | 2.18 | 167.52 |

## Forecast Accuracy Summary

| Mae 3 Day Moving Average | Mape 3 Day Moving Average | Evaluated Days 3 Day | Mae 7 Day Moving Average | Mape 7 Day Moving Average | Evaluated Days 7 Day | Better Method | Smoother Method |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 40.85 | 109.53% | 156 | 31.73 | 102.97% | 152 | 7-day moving average | 7-day moving average |

## Supporting Appendix Capacity Summary

Capacity planning is included only as supporting appendix analysis. It is not one of the two main OM tools.

| Shortage Hour | Peak Hourly Demand | Current Staff | Required Staff | Utilization | Capacity Gap |
| --- | --- | --- | --- | --- | --- |
| 10:00 | 57 | 2 | 3 | 114.00% | 7 |
| 11:00 | 62 | 1 | 3 | 248.00% | 37 |
| 12:00 | 52 | 2 | 3 | 104.00% | 2 |
| 15:00 | 37 | 1 | 2 | 148.00% | 12 |
| 16:00 | 30 | 1 | 2 | 120.00% | 5 |
| 19:00 | 28 | 1 | 2 | 112.00% | 3 |

## Recommendation Matrix

| Problem Area | Evidence From Analysis | Recommended Action | Expected Operational Benefit | Implementation Difficulty | Responsible Contribution |
| --- | --- | --- | --- | --- | --- |
| Main inventory policy | A-class items contribute 78.61% of demand, and the top five items are Coffee, Bread, Tea, Cake, and Pastry. | Implement a priority inventory policy for A-class items, especially Coffee, Bread, Tea, Cake, and Pastry. | Lower stockout risk for the products responsible for most demand. | Medium | Inventory Analysis |
| Inventory prioritization | A-class items are Coffee, Bread, Tea, Cake, Pastry, Sandwich, Medialuna, Hot Chocolate, Cookies, Brownie, Farm House, Muffin, Juice. | Use ABC classification to decide which products need strict daily control. | Management attention is focused on the most important items. | Low | ABC Classification |
| Order quantity planning | Coffee has the highest EOQ at 2034.88 units. | Set EOQ-based ordering policies for A-class items. | Better balance between ordering frequency and holding cost. | Medium | EOQ, Safety Stock, and Reorder Point |
| Replenishment timing | Bread has the highest reorder point at 65.06 units. | Use reorder points and safety stock as replenishment triggers for high-demand items. | More reliable product availability during lead time. | Medium | EOQ, Safety Stock, and Reorder Point |
| Weekly production planning | The better forecast method is 7-day moving average with 3-day MAPE 109.53% and 7-day MAPE 102.97%. | Use the 7-day moving average as the weekly production planning baseline. | More disciplined daily preparation and purchasing quantities. | Low | Forecasting and Final Recommendations |
| Low-demand product review | C-class items represent 69.15% of items but a small share of demand. | Review C-class items for possible reduction, bundling, or promotion. | Less complexity and lower slow-moving inventory exposure. | Medium | ABC Classification |
| Management control cycle | Demand patterns, ABC classes, EOQ values, and forecast results change when new data is added. | Track demand weekly and update assumptions monthly. | Keeps planning parameters aligned with actual demand behavior. | Low | Forecasting and Final Recommendations |
| Supporting capacity note | Peak observed hourly demand is 62 item records at 11:00; shortage hours are 10:00, 11:00, 12:00, 15:00, 16:00, 19:00. | Keep capacity planning outputs in the appendix and use them only as secondary support for peak-hour preparation. | Provides context for peak-hour pressure without making capacity planning a main OM tool. | Medium | Supporting Capacity Appendix |

## Implementation Plan

| Phase | Timeline | Action | Owner | Resources Needed | Risk | Mitigation |
| --- | --- | --- | --- | --- | --- | --- |
| Phase 1 | Week 1 | Confirm cleaned dataset, top items, demand evidence, and A-class products. | Bushra Khan and Mariam | Cleaned CSVs, demand charts, ABC Pareto chart | Misreading item-record demand as customer count | State that product demand is measured by item records throughout the report. |
| Phase 2 | Week 2 | Apply EOQ, safety stock, and reorder point policies to A-class items. | Muhammad Arsal | EOQ/ROP table and synthetic operational assumptions | Assumptions may not match a real bakery's exact costs | Label assumptions clearly and update them if actual supplier data becomes available. |
| Phase 3 | Week 3 onward | Use the 7-day moving average forecast in weekly production and purchasing reviews. | Zainab Bilal | Forecast results, forecast accuracy summary, weekly demand update | Moving average may lag after unusual events | Use the forecast as a baseline and manually adjust for holidays, promotions, or closures. |
| Phase 4 | Monthly | Review ABC classes, EOQ/ROP values, forecast results, and assumptions. | All team members | Latest transaction extract and updated assumptions file | Old planning parameters may become outdated | Schedule a monthly parameter review and document any changes in the appendix. |
| Appendix support | As needed | Review capacity planning outputs only as supporting peak-hour context. | Rukh e Zahra | Capacity plan and staff required chart | Capacity planning may appear to be a third main OM tool | Label it clearly as supporting appendix analysis only. |

## Assumptions Table

| Item | Unit Cost | Selling Price | Ordering Cost | Annual Holding Rate | Lead Time Days | Service Level | Z Score | Daily Demand Std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coffee | 0.55 | 2.30 | 17.68 | 0.20 | 1 | 0.97 | 1.88 | 11.43 |
| Bread | 0.75 | 2.60 | 20.12 | 0.21 | 2 | 0.97 | 1.88 | 8.74 |
| Tea | 0.30 | 1.80 | 20.30 | 0.23 | 1 | 0.97 | 1.88 | 4.15 |
| Cake | 3.20 | 7.50 | 32.20 | 0.24 | 3 | 0.97 | 1.88 | 4.96 |
| Pastry | 0.95 | 2.75 | 26.07 | 0.18 | 2 | 0.97 | 1.88 | 3.59 |
| Sandwich | 2.00 | 5.50 | 21.00 | 0.20 | 3 | 0.95 | 1.65 | 3.49 |
| Medialuna | 0.80 | 2.40 | 18.55 | 0.21 | 2 | 0.95 | 1.65 | 3.55 |
| Hot Chocolate | 0.65 | 2.75 | 19.77 | 0.23 | 1 | 0.95 | 1.65 | 2.97 |
| Cookies | 0.55 | 1.80 | 21.18 | 0.24 | 2 | 0.95 | 1.65 | 2.71 |
| Brownie | 0.85 | 2.60 | 23.98 | 0.18 | 2 | 0.95 | 1.65 | 4.06 |
| Farm House | 1.30 | 3.80 | 27.30 | 0.20 | 3 | 0.95 | 1.65 | 2.34 |
| Muffin | 0.90 | 2.70 | 17.15 | 0.21 | 2 | 0.95 | 1.65 | 3.72 |
| Juice | 0.95 | 2.80 | 19.07 | 0.23 | 1 | 0.90 | 1.28 | 2.18 |
