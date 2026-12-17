from pathlib import Path
import random, sqlite3,csv,datetime as dt, math
P=Path(__file__).resolve().parent; r=random.Random(42)
db=P.parent/'sql/dmart.sqlite'; db.unlink(missing_ok=True); c=sqlite3.connect(db)
def table(name, schema, rows):
 c.execute(f'CREATE TABLE {name} ({schema})'); c.executemany(f'INSERT INTO {name} VALUES ({",".join("?" for _ in rows[0])})',rows)
 cur=c.execute(f'SELECT * FROM {name}');
 with (P/f'{name}.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow([x[0] for x in cur.description]);w.writerows(cur)
cities=['Mumbai','Pune','Surat','Ahmedabad','Thane','Chennai','Bengaluru','Hyderabad','Nagpur','Nashik','Vadodara','Rajkot','Indore','Bhopal','Coimbatore']
stores=[(i+1,x,r.randrange(18000,45000,1000)) for i,x in enumerate(cities)];table('stores','store_id INTEGER PRIMARY KEY, city TEXT, sqft INTEGER',stores)
cats={'Staples':['Rice','Atta','Dal','Sugar','Oil'],'Packaged food':['Biscuits','Noodles','Tea','Cereal','Snacks'],'Dairy':['Milk','Curd','Paneer','Butter','Cheese'],'Personal care':['Soap','Shampoo','Toothpaste','Lotion','Face wash'],'Household':['Detergent','Cleaner','Tissues','Dishwash','Mop'],'Apparel':['T-shirt','Socks','Towel','Leggings','Shirt']}
products=[]
for cat,names in cats.items():
 for name in names:
  for pack in range(1,6):
   price=r.randrange(40,450,5)*pack/2; margin=r.uniform(.12,.19) if cat=='Staples' else r.uniform(.20,.34); products.append((len(products)+1,cat,f'{name} variant {pack}',price,round(price*(1-margin),2)))
table('products','sku_id INTEGER PRIMARY KEY, category TEXT, product TEXT, mrp REAL, unit_cost REAL',products)
start=dt.date(2024,4,1); days=[start+dt.timedelta(days=i) for i in range(730)]; days=[d for d in days if d<dt.date(2026,4,1)]; table('calendar','date TEXT PRIMARY KEY, month TEXT, fiscal_year TEXT',[(str(d),str(d)[:7], 'FY'+str(d.year+(d.month>=4))) for d in days]); months=sorted(set(str(d)[:7] for d in days)); sales=[]; inv=[]; expenses=[]; idx=0
for sid,city,area in stores:
 for month in months:
  ds=[d for d in days if str(d).startswith(month)]; season=1.25 if int(month[-2:]) in (10,11) else 1; rev=0
  for sku,cat,name,price,cost in products:
   opening=0 if month==months[0] else prev[(sid,sku)]; demand=max(5,int(r.gauss(85,25)*area/30000*season*(1.1 if month>='2025-04' else 1))); received=max(0,demand+ r.randint(-15,30)-opening); shrink=min(opening+received,r.choices([0,1,2,3],[65,20,10,5])[0]); units=min(demand,opening+received-shrink); closing=opening+received-shrink-units
   if month==months[0] and sid==1 and sku==1: prev={}
   prev[(sid,sku)]=closing; inv.append((sid,sku,month+'-01',opening,received,units,shrink,closing,demand-units,round(shrink*cost,2)))
   chunks=min(units,r.randint(3,5)); remaining=units
   for j in range(chunks):
    qty=remaining if j==chunks-1 else max(1,remaining//(chunks-j)); remaining-=qty; disc=r.choice([.02,.04,.06,.08,.10,.15] if sid!=3 else [.08,.12,.15,.20]); sp=round(price*(1-disc),2); idx+=1; revenue=round(qty*sp,2); rev+=revenue; sales.append((idx,str(r.choice(ds)),sid,sku,qty,disc,sp,revenue,round(qty*cost,2)))
  expenses.append((sid,month+'-01',round(area*12,2),round(area*9,2),round(area*2,2),round(area*1.5,2)))
table('sales','line_id INTEGER PRIMARY KEY, date TEXT, store_id INTEGER, sku_id INTEGER, units INTEGER, discount REAL, selling_price REAL, revenue REAL, cogs REAL',sales)
table('inventory','store_id INTEGER, sku_id INTEGER, date TEXT, opening INTEGER, received INTEGER, sold INTEGER, shrink INTEGER, closing INTEGER, unmet_demand INTEGER, shrink_cost REAL, PRIMARY KEY(store_id,sku_id,date)',inv)
table('expenses','store_id INTEGER, date TEXT, rent REAL, payroll REAL, utilities REAL, other REAL, PRIMARY KEY(store_id,date)',expenses)
c.executescript('''CREATE INDEX sales_keys ON sales(store_id,sku_id,date); CREATE VIEW store_month AS WITH s AS (SELECT store_id,substr(date,1,7) month,sum(revenue) revenue,sum(cogs) cogs FROM sales GROUP BY 1,2), i AS (SELECT store_id,substr(date,1,7) month,sum(shrink_cost) shrink FROM inventory GROUP BY 1,2) SELECT s.*,i.shrink,e.rent+e.payroll+e.utilities+e.other opex,s.revenue-s.cogs-i.shrink-e.rent-e.payroll-e.utilities-e.other profit FROM s JOIN i USING(store_id,month) JOIN expenses e ON e.store_id=s.store_id AND substr(e.date,1,7)=s.month;''');c.commit()
