# Viva Defense Notes

## Shared Opening Line

Our project is titled **Inventory Planning and Demand Forecasting for a Bakery Using Public Transaction Data**. We used the Kaggle public bakery transaction dataset and applied two main Operations Management tools: **Inventory Analysis** and **Forecasting**. Inventory Analysis includes ABC classification, EOQ, safety stock, and reorder point. Forecasting includes 3-day and 7-day moving average demand forecasting. Capacity planning is included only as supporting appendix analysis. The transaction data is real/public, while internal cost and capacity variables are synthetic assumptions for academic Operations Management analysis because they are not included in the public dataset.

## Main Recommendation

The bakery should implement a priority inventory policy for A-class items, especially Coffee, Bread, Tea, Cake, and Pastry, using ABC classification with EOQ and reorder-point triggers, supported by a 7-day moving average forecast for weekly production planning.

## Bushra Khan - 2022139

**Assigned contribution:** Demand Data and Pattern Summary

**60 to 90 second speaking script:**  
My part prepares the demand evidence used by the two main OM tools. I analyzed the cleaned transaction data by date, hour, weekday, product, month, period of day, and weekend status. The cleaned dataset contains 20,507 item records across 9,465 transactions. The busiest date is 2017-02-04, the busiest hour is 11:00, and the busiest weekday is Saturday. The top five products are Coffee, Bread, Tea, Cake, Pastry, which together represent 59.06% of total item demand. These demand patterns support the inventory analysis and forecasting sections by showing which products and time periods matter most.

**Chart or table to show:** `outputs/charts/daily_demand_trend.png`, `outputs/charts/hourly_demand_pattern.png`, `outputs/charts/top_10_items.png`, and `outputs/top_10_items.csv`.

| Likely Viva Question | Strong Answer |
| --- | --- |
| Why did you use item records as demand? | The dataset records item lines, so item records directly represent product-level demand for production and inventory decisions. |
| What is the busiest hour? | The busiest hour is 11:00, with 3,102 item records across the dataset. |
| Which products are most important in demand analysis? | The top five are Coffee, Bread, Tea, Cake, Pastry. |
| Is demand stable or variable? | Demand is moderately variable, based on a coefficient of variation of 0.349. |
| Is demand analysis a separate main OM tool in this project? | No. It is supporting evidence used for the two main tools: inventory analysis and forecasting. |

**Difficult question:** Why did you not remove duplicate rows?  
**Best answer:** Duplicate item lines can represent multiple units of the same item in one transaction. Since the dataset is line-item demand data, removing duplicates would understate real product demand.

## Mariam - 2022208

**Assigned contribution:** ABC Classification

**60 to 90 second speaking script:**  
My section is part of the first main OM tool, Inventory Analysis. I classified products using ABC analysis by ranking all items by demand count, calculating each item's demand percentage, and then calculating cumulative demand percentage. A-class items are the products up to the 80 percent cumulative demand threshold. In our results, there are 13 A-class items: Coffee, Bread, Tea, Cake, Pastry, Sandwich, Medialuna, Hot Chocolate, Cookies, Brownie, Farm House, Muffin, Juice. These items represent only 13.83% of the item list but contribute 78.61% of demand. This supports strict control for A items, regular review for B items, and simpler control for C items.

**Chart or table to show:** `outputs/charts/abc_pareto_chart.png`, `outputs/abc_classification.csv`, and `outputs/abc_summary_by_class.csv`.

| Likely Viva Question | Strong Answer |
| --- | --- |
| What is ABC analysis? | ABC analysis classifies items by importance so management can focus attention on products that drive most demand. |
| What rule did you use? | A items are up to 80 percent cumulative demand, B items are above 80 and up to 95 percent, and C items are above 95 percent. |
| Which items are A-class? | Coffee, Bread, Tea, Cake, Pastry, Sandwich, Medialuna, Hot Chocolate, Cookies, Brownie, Farm House, Muffin, Juice. |
| Why is ABC based on demand rather than profit? | The public dataset provides transactions and items, but it does not provide real unit profit or margin data. |
| How does ABC fit the two-tool requirement? | ABC is one component of the main Inventory Analysis tool, along with EOQ, safety stock, and reorder point. |

**Difficult question:** If ABC usually uses annual consumption value, why did you use demand count?  
**Best answer:** Annual consumption value needs real unit cost or value by item. The public dataset does not include that information, so demand count is the most defensible real-data basis for this academic analysis.

## Muhammad Arsal - 2022350

**Assigned contribution:** EOQ, Safety Stock, and Reorder Point

**60 to 90 second speaking script:**  
My section completes the first main OM tool, Inventory Analysis, by converting A-class demand into inventory planning decisions. I used A-class items because they represent the majority of demand. Since the public dataset does not include supplier cost, ordering cost, holding cost, lead time, service level, or internal inventory records, I used clearly stated synthetic assumptions for academic OM calculations. EOQ estimates the order quantity that balances ordering and holding costs. Safety stock protects against demand variation during lead time, and reorder point tells the bakery when to reorder. In our output, Coffee has the highest EOQ at 2,034.88 units, while Bread has the highest reorder point at 65.06 units.

**Chart or table to show:** `outputs/eoq_reorder_point.csv`, `data/synthetic_operational_assumptions.csv`, `outputs/charts/eoq_by_item.png`, and `outputs/charts/reorder_point_by_item.png`.

| Likely Viva Question | Strong Answer |
| --- | --- |
| What is the EOQ formula? | EOQ equals the square root of (2 x annual demand x ordering cost) divided by annual holding cost per unit. |
| What is safety stock? | Safety stock is extra inventory kept to reduce stockout risk during lead time demand variation. |
| What is reorder point? | Reorder point is expected demand during lead time plus safety stock. |
| Why are assumptions necessary? | The transaction data is real/public, while internal cost and capacity variables are synthetic assumptions for academic Operations Management analysis because they are not included in the public dataset. |
| Why only A-class items? | A-class items drive most demand, so applying tighter inventory control there gives the greatest operational benefit. |

**Difficult question:** Are the EOQ results exact recommendations for a real bakery?  
**Best answer:** They are academically valid OM calculations based on stated assumptions. A real bakery should replace the assumptions with actual supplier cost, lead time, waste, and storage data before final implementation.

## Rukh e Zahra - 2022508

**Assigned contribution:** Supporting Capacity Appendix

**60 to 90 second speaking script:**  
My section is supporting appendix analysis, not a main OM tool. It evaluates whether current staffing capacity is enough during different hours of the day, using item records as the capacity basis. The analysis assumes one staff member can handle 25 item records per hour. Normal hours have one staff member, while morning peak and lunch peak hours have two staff members. For each hour, I compared peak observed hourly demand with current capacity, calculated required staff, utilization, and capacity gaps. The highest observed hourly demand is 62 item records at 11:00. The capacity shortage hours are 10:00, 11:00, 12:00, 15:00, 16:00, 19:00. These findings are useful as appendix support, but the main project recommendation remains focused on inventory planning and forecasting.

**Chart or table to show:** `outputs/capacity_plan.csv`, `outputs/capacity_summary.csv`, `outputs/charts/hourly_capacity_vs_demand.png`, and `outputs/charts/staff_required_by_hour.png`.

| Likely Viva Question | Strong Answer |
| --- | --- |
| Is capacity planning one of the main OM tools? | No. It is included only as supporting appendix analysis. The two main tools are Inventory Analysis and Forecasting. |
| What capacity assumption was used? | One staff member can handle 25 item records per hour. |
| Which hours need attention? | The capacity shortage hours are 10:00, 11:00, 12:00, 15:00, 16:00, 19:00. |
| Why use item records? | The project consistently measures product demand through item records, and the assumption explicitly states capacity in item records per hour. |
| How can batch preparation help? | Preparing high-demand products before peak hours can support availability and service during busy periods, but this is a secondary appendix suggestion. |

**Difficult question:** Why include capacity planning if the assignment allows only one or two OM tools?  
**Best answer:** We are not presenting it as a main OM tool. It is kept in the appendix because the outputs were already generated and they provide supporting context, while the main analysis uses only Inventory Analysis and Forecasting.

## Zainab Bilal - 2022635

**Assigned contribution:** Forecasting and Final Recommendations

**60 to 90 second speaking script:**  
My section is the second main OM tool, Forecasting, and it also connects the findings into the final recommendation. I used 3-day and 7-day moving averages. The 3-day method reacts faster, while the 7-day method is smoother because it uses more past days. In our results, the 7-day moving average performed better on MAPE. The 3-day MAE is 40.85, and the 7-day MAE is 31.73. Based on all findings, our main recommendation is that the bakery should implement a priority inventory policy for A-class items, especially Coffee, Bread, Tea, Cake, and Pastry, using ABC classification with EOQ and reorder-point triggers, supported by a 7-day moving average forecast for weekly production planning.

**Chart or table to show:** `outputs/forecast_accuracy_summary.csv`, `outputs/charts/forecast_comparison.png`, `outputs/recommendation_matrix.csv`, and `outputs/implementation_plan.csv`.

| Likely Viva Question | Strong Answer |
| --- | --- |
| Why use moving averages? | They are simple, transparent, easy to update, and suitable for short-term operational planning. |
| Which forecast is smoother? | The 7-day moving average is smoother because it averages a longer period. |
| Which method performed better? | The 7-day moving average performed better based on MAPE in this run. |
| How can managers use the forecast? | They can use it as a weekly production and purchasing baseline, especially for priority A-class items. |
| What are the two main OM tools in the final project? | Inventory Analysis and Forecasting. Capacity planning is appendix/supporting analysis only. |

**Difficult question:** MAPE is high. Does that make forecasting useless?  
**Best answer:** No. High MAPE shows demand variability and sensitivity to low-demand days, but the forecast still provides a transparent baseline. It should be combined with managerial judgment for special days.
