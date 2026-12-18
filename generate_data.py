"""Generate deterministic synthetic e-commerce CSVs."""
from pathlib import Path
import csv, random
from datetime import date, timedelta
random.seed(42)
ROOT=Path(__file__).resolve().parent
DATA=ROOT/"data"; DATA.mkdir(exist_ok=True)
def write(name, rows):
    with (DATA/name).open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
cities=[("Mumbai","West"),("Pune","West"),("Bengaluru","South"),("Chennai","South"),("Delhi","North"),("Jaipur","North"),("Kolkata","East"),("Hyderabad","South")]
customers=[]
for i in range(1,1201):
    city,region=random.choice(cities)
    customers.append(dict(customer_id=f"C{i:05d}",city=city,region=region,signup_date=(date(2022,1,1)+timedelta(days=random.randrange(1400))).isoformat(),customer_segment=random.choice(["Consumer","Corporate","Small Business"])))
write("customers.csv",customers)
products=[]
for i in range(1,91):
    cat=random.choice(["Electronics","Home & Kitchen","Fashion","Sports","Books","Beauty"]); price=round(random.uniform(250,25000),2)
    products.append(dict(product_id=f"P{i:04d}",product_name=f"{cat} Product {i:03d}",category=cat,unit_price=price,unit_cost=round(price*random.uniform(.48,.82),2)))
write("products.csv",products)
orders=[]
for i in range(1,4201):
    orders.append(dict(order_id=f"O{i:06d}",customer_id=random.choice(customers)["customer_id"],order_date=(date(2024,1,1)+timedelta(days=random.randrange(730))).isoformat(),channel=random.choice(["Website","Mobile App","Marketplace"]),payment_method=random.choice(["UPI","Card","Net Banking","Cash on Delivery"]),order_status=random.choice(["Delivered","Delivered","Delivered","Delivered","Cancelled","Returned","Shipped"])))
write("orders.csv",orders)
items=[]
for order in orders:
    for _ in range(random.choices([1,2,3,4],[.25,.4,.25,.1])[0]):
        p=random.choice(products); items.append(dict(order_id=order["order_id"],product_id=p["product_id"],quantity=random.randint(1,4)))
write("order_items.csv",items)
print("Synthetic data generated in",DATA)
