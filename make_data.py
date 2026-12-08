"""Creates a SYNTHETIC (made-up) messy sales file for practice."""
import csv, random
from datetime import date, timedelta
random.seed(7)
products={'Laptop':45000,'Phone':18000,'Headphones':2000,'Monitor':11000,'Keyboard':900}
rows=[]
for i in range(1,501):
    p=random.choice(list(products)); d=date(2025,1,1)+timedelta(random.randrange(365))
    region=random.choice(['North','South','East','West'])
    if i%17==0: region=' '+region.lower()+' '
    qty='' if i%41==0 else random.randint(1,5)
    day=d.strftime('%d/%m/%Y') if i%13==0 else d.isoformat()
    rows.append([i,day,region,p,qty,products[p]])
rows+=random.sample(rows,15)
with open('sales_raw.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['order_id','order_date','region','product','quantity','unit_price']); w.writerows(rows)
