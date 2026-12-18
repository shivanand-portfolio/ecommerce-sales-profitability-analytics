# Power BI Dashboard Guide

Import `customers.csv`, `products.csv`, `orders.csv`, and `order_items.csv` from the generated `data/` folder. Create relationships using customer_id, product_id and order_id.

## Suggested KPI cards
- Total Revenue = SUM(order_items[sales])
- Total Profit = SUM(order_items[profit])
- Profit Margin = DIVIDE([Total Profit],[Total Revenue])
- Delivered Orders = CALCULATE(DISTINCTCOUNT(orders[order_id]),orders[status]="Delivered")
- Average Order Value = DIVIDE([Total Revenue],[Delivered Orders])

## Suggested report pages
1. Executive overview: revenue, profit, margin, orders and monthly trends.
2. Product performance: revenue and profit by category and product.
3. Customer & region: revenue by customer segment, city and region.

Filter sales measures to delivered orders when matching the Python analysis. Label all data as synthetic.
