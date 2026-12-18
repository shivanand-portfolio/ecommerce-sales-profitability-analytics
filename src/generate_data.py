"""Generate synthetic e-commerce tables for analysis."""
from pathlib import Path
import numpy as np
import pandas as pd
rng=np.random.default_rng(42); root=Path(__file__).resolve().parents[1]; d=root/'data'; d.mkdir(exist_ok=True)
nc,npd,no=1200,90,4200
customers=pd.DataFrame({'customer_id':range(1,nc+1),'segment':rng.choice(['Consumer','Corporate','Small Business'],nc,p=[.58,.27,.15]),'city':rng.choice(['Mumbai','Pune','Bengaluru','Delhi','Hyderabad','Chennai'],nc)})
products=pd.DataFrame({'product_id':range(1,npd+1),'category':rng.choice(['Technology','Furniture','Office Supplies','Accessories'],npd),'unit_cost':rng.uniform(80,1800,npd).round(2)})
products['unit_price']=(products.unit_cost*rng.uniform(1.18,1.85,npd)).round(2)
orders=pd.DataFrame({'order_id':range(1,no+1),'customer_id':rng.integers(1,nc+1,no),'order_date':pd.to_datetime('2023-01-01')+pd.to_timedelta(rng.integers(0,1095,no),unit='D'),'discount':rng.choice([0,.05,.10,.15,.20],no),'region':rng.choice(['West','South','North','East'],no),'status':rng.choice(['Delivered','Returned','Cancelled'],no,p=[.91,.06,.03])})
items=pd.DataFrame({'order_item_id':range(1,10440),'order_id':rng.integers(1,no+1,10439),'product_id':rng.integers(1,npd+1,10439),'quantity':rng.integers(1,5,10439)}).merge(products,on='product_id').merge(orders[['order_id','discount']],on='order_id')
items['sales']=(items.quantity*items.unit_price*(1-items.discount)).round(2); items['cost']=(items.quantity*items.unit_cost).round(2); items['profit']=(items.sales-items.cost).round(2)
customers.to_csv(d/'customers.csv',index=False); products.to_csv(d/'products.csv',index=False); orders.to_csv(d/'orders.csv',index=False); items[['order_item_id','order_id','product_id','quantity','sales','cost','profit']].to_csv(d/'order_items.csv',index=False)
print('Synthetic datasets generated in',d)
