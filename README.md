# E-Commerce Sales & Profitability Analytics

Advanced portfolio project using **Python, PostgreSQL, and Power BI** to evaluate sales performance and profitability.

## Business questions
- How do revenue, profit, and margin trend over time?
- Which product categories and products contribute most to profit?
- Which customer segments drive revenue?

## Dataset
Generate reproducible synthetic data (1,200 customers, 90 products, 4,200 orders and order lines) using a fixed random seed. No real customer or retailer data is used.

## Run locally
```bash
pip install -r requirements.txt
python src/generate_data.py
python src/analyze_sales.py
```

Outputs are written to `outputs/`. SQL queries are in `sql/analysis.sql`.

## Power BI
Import the four CSV files from `data/` and create KPI cards for Revenue, Profit, Profit Margin, Orders and Average Order Value. Add monthly trend, category profitability, regional and customer-segment visuals.

## Repository contents
- `src/` reproducible generator and analysis
- `sql/` PostgreSQL CTE and window-function queries
- `data/` generated locally by the generator
- `outputs/` analysis exports generated locally

**Note:** This is synthetic demonstration data, not actual business performance.
