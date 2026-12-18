"""Analyze delivered sales, profit, margins and customer segments."""
from pathlib import Path
import pandas as pd
root=Path(__file__).resolve().parents[1]; d=root/'data'; out=root/'outputs'; out.mkdir(exist_ok=True)
if not (d/'orders.csv').exists():
 import subprocess,sys; subprocess.run([sys.executable,str(root/'src'/'generate_data.py')],check=True)
o=pd.read_csv(d/'orders.csv',parse_dates=['order_date']); c=pd.read_csv(d/'customers.csv'); p=pd.read_csv(d/'products.csv'); i=pd.read_csv(d/'order_items.csv')
valid=o[o.status.eq('Delivered')]; x=i.merge(valid,on='order_id').merge(p[['product_id','category']],on='product_id').merge(c[['customer_id','segment']],on='customer_id')
rev=x.sales.sum(); prof=x.profit.sum(); print(f"Delivered orders: {valid.order_id.nunique():,}\nRevenue: {rev:,.2f}\nProfit: {prof:,.2f}\nProfit margin: {100*prof/rev:.2f}%\nAverage order value: {x.groupby('order_id').sales.sum().mean():,.2f}")
x.assign(month=x.order_date.dt.to_period('M').astype(str)).groupby('month').agg(revenue=('sales','sum'),profit=('profit','sum')).to_csv(out/'monthly_kpis.csv')
x.groupby('category').agg(revenue=('sales','sum'),profit=('profit','sum')).sort_values('profit',ascending=False).to_csv(out/'category_profitability.csv')
x.groupby('segment').agg(revenue=('sales','sum'),profit=('profit','sum')).to_csv(out/'segment_performance.csv')
