"""Create executive KPIs and charts from generated CSV data."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent; D=ROOT/"data"; O=ROOT/"outputs"; O.mkdir(exist_ok=True)
if not (D/"orders.csv").exists(): raise SystemExit("Run python generate_data.py first")
customers=pd.read_csv(D/"customers.csv"); products=pd.read_csv(D/"products.csv")
orders=pd.read_csv(D/"orders.csv",parse_dates=["order_date"]); items=pd.read_csv(D/"order_items.csv")
for n,x in {"customers":customers,"products":products,"orders":orders,"order_items":items}.items():
    print(n,"rows",len(x),"duplicates",x.duplicated().sum(),"nulls",x.isna().sum().sum())
f=items.merge(orders,on="order_id",validate="many_to_one").merge(products,on="product_id",validate="many_to_one").merge(customers[["customer_id","city","region","customer_segment"]],on="customer_id",validate="many_to_one")
f["revenue"]=f.quantity*f.unit_price; f["profit"]=f.quantity*(f.unit_price-f.unit_cost)
d=f[f.order_status.eq("Delivered")].copy(); rev=d.revenue.sum(); profit=d.profit.sum(); n=orders.loc[orders.order_status.eq("Delivered"),"order_id"].nunique()
k=pd.DataFrame({"metric":["Delivered Revenue","Gross Profit","Gross Margin %","Delivered Orders","Average Order Value","Customers"],"value":[rev,profit,100*profit/rev if rev else 0,n,rev/n if n else 0,d.customer_id.nunique()]})
k.to_csv(O/"executive_kpis.csv",index=False)
m=d.assign(month=d.order_date.dt.to_period("M").astype(str)).groupby("month",as_index=False).agg(revenue=("revenue","sum"),gross_profit=("profit","sum"),orders=("order_id","nunique")); m.to_csv(O/"monthly_performance.csv",index=False)
c=d.groupby("category",as_index=False).agg(revenue=("revenue","sum"),gross_profit=("profit","sum"),units=("quantity","sum")); c["margin_pct"]=100*c.gross_profit/c.revenue; c.to_csv(O/"category_performance.csv",index=False)
d.groupby("region",as_index=False).agg(revenue=("revenue","sum"),gross_profit=("profit","sum"),orders=("order_id","nunique")).to_csv(O/"regional_performance.csv",index=False)
plt.figure(figsize=(11,5)); plt.plot(m.month,m.revenue,marker="o"); plt.xticks(rotation=60,ha="right"); plt.title("Monthly Delivered Revenue"); plt.tight_layout(); plt.savefig(O/"monthly_revenue.png",dpi=150); plt.close()
plt.figure(figsize=(8,5)); c.sort_values("revenue").plot(kind="barh",x="category",y="revenue",legend=False); plt.title("Revenue by Category"); plt.tight_layout(); plt.savefig(O/"category_revenue.png",dpi=150); plt.close()
print(k.to_string(index=False)); print("Results saved in",O)
