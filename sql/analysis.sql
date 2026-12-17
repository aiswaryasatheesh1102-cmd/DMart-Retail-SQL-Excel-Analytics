-- 1 Executive KPIs
SELECT SUM(revenue) revenue,SUM(cogs) cogs,SUM(shrink) shrink,SUM(opex) opex,SUM(profit) profit,SUM(profit)/SUM(revenue) margin FROM store_month;
-- 2 Store scorecard
SELECT city,SUM(revenue) revenue,SUM(profit) profit,SUM(profit)/SUM(revenue) margin,SUM(revenue)/sqft sales_per_sqft FROM store_month JOIN stores USING(store_id) GROUP BY store_id ORDER BY margin;
-- 3 Category gross margin (before shrink and opex)
SELECT category,SUM(revenue) revenue,SUM(revenue-cogs) gross_profit,SUM(revenue-cogs)/SUM(revenue) margin FROM sales JOIN products USING(sku_id) GROUP BY category ORDER BY margin;
-- 4 Monthly growth
WITH m AS (SELECT month,SUM(revenue) revenue,SUM(profit) profit FROM store_month GROUP BY month), y AS (SELECT *,LAG(revenue,12) OVER(ORDER BY month) prior FROM m) SELECT *, (revenue-prior)/NULLIF(prior,0) yoy FROM y;
-- 5 Inventory risk
SELECT city,SUM(unmet_demand) unmet_units,SUM(shrink_cost) shrink_cost,SUM(sold) sold FROM inventory JOIN stores USING(store_id) GROUP BY city ORDER BY unmet_units DESC;
-- 6 SKU ranking
WITH p AS (SELECT sku_id,category,product,SUM(revenue-cogs) gross_profit FROM sales JOIN products USING(sku_id) GROUP BY sku_id) SELECT *,DENSE_RANK() OVER(PARTITION BY category ORDER BY gross_profit DESC) category_rank FROM p;
-- 7 Discount cap scenario, fixed volume
SELECT SUM(CASE WHEN discount>0.10 THEN units*(ROUND(mrp*0.90,2)-selling_price) ELSE 0 END) incremental_profit FROM sales JOIN products USING(sku_id);
-- 8 Inventory reconciliation
SELECT COUNT(*) bad_rows FROM inventory WHERE opening+received-sold-shrink<>closing OR closing<0;
-- 9 Sales and inventory reconciliation
WITH s AS (SELECT store_id,sku_id,substr(date,1,7) month,SUM(units) units FROM sales GROUP BY 1,2,3) SELECT COUNT(*) bad_rows FROM inventory i LEFT JOIN s ON i.store_id=s.store_id AND i.sku_id=s.sku_id AND substr(i.date,1,7)=s.month WHERE i.sold<>COALESCE(s.units,0);
-- 10 Referential integrity
SELECT COUNT(*) bad_rows FROM sales s LEFT JOIN stores t USING(store_id) LEFT JOIN products p USING(sku_id) LEFT JOIN calendar d ON s.date=d.date WHERE t.store_id IS NULL OR p.sku_id IS NULL OR d.date IS NULL;
