# Power BI Build Guide — E-Commerce

## Import and model
Run `python generate_data.py`, then import the four CSVs from `data/`.
Create one-to-many, single-direction relationships:
- customers[customer_id] → orders[customer_id]
- orders[order_id] → order_items[order_id]
- products[product_id] → order_items[product_id]
Create a Calendar table and relate it to orders[order_date].

## DAX measures
```DAX
Delivered Revenue =
CALCULATE(SUMX(order_items, order_items[quantity] * RELATED(products[unit_price])), orders[order_status] = "Delivered")
Gross Profit =
CALCULATE(SUMX(order_items, order_items[quantity] * (RELATED(products[unit_price]) - RELATED(products[unit_cost]))), orders[order_status] = "Delivered")
Gross Margin % = DIVIDE([Gross Profit], [Delivered Revenue])
Delivered Orders = CALCULATE(DISTINCTCOUNT(orders[order_id]), orders[order_status] = "Delivered")
Average Order Value = DIVIDE([Delivered Revenue], [Delivered Orders])
```

## Dashboard pages
1. Executive overview: Revenue, Profit, Margin, Orders, AOV, monthly trend.
2. Product performance: category revenue/profit, top products, margin matrix.
3. Customer and geography: segment, region, repeat purchase, city.
4. Operations: order status, sales channel and payment mix.
Add date, region, category, channel and segment slicers. Validate against Python outputs. PBIX is not included; build it using this guide.
