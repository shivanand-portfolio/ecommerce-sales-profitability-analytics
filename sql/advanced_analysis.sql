-- Import CSVs into PostgreSQL tables with matching names.
-- Monthly performance and MoM growth
WITH monthly AS (
 SELECT DATE_TRUNC('month',o.order_date)::date month,
 SUM(oi.quantity*p.unit_price) revenue,
 SUM(oi.quantity*(p.unit_price-p.unit_cost)) gross_profit
 FROM orders o JOIN order_items oi USING(order_id) JOIN products p USING(product_id)
 WHERE o.order_status='Delivered' GROUP BY 1
)
SELECT month,revenue,gross_profit,
 ROUND(100*(revenue-LAG(revenue) OVER(ORDER BY month))/NULLIF(LAG(revenue) OVER(ORDER BY month),0),2) mom_growth_pct
FROM monthly ORDER BY month;

-- Category share and rank
WITH s AS (SELECT p.category,SUM(oi.quantity*p.unit_price) revenue
 FROM orders o JOIN order_items oi USING(order_id) JOIN products p USING(product_id)
 WHERE o.order_status='Delivered' GROUP BY p.category)
SELECT category,revenue,ROUND(100*revenue/SUM(revenue) OVER(),2) contribution_pct,
 DENSE_RANK() OVER(ORDER BY revenue DESC) category_rank FROM s ORDER BY category_rank;

-- Repeat customer analysis
WITH c AS (SELECT o.customer_id,COUNT(DISTINCT o.order_id) delivered_orders,
 SUM(oi.quantity*p.unit_price) lifetime_revenue
 FROM orders o JOIN order_items oi USING(order_id) JOIN products p USING(product_id)
 WHERE o.order_status='Delivered' GROUP BY o.customer_id)
SELECT COUNT(*) FILTER(WHERE delivered_orders>1) repeat_customers,COUNT(*) customers,
 ROUND(100.0*COUNT(*) FILTER(WHERE delivered_orders>1)/COUNT(*),2) repeat_pct,
 AVG(lifetime_revenue) avg_customer_revenue FROM c;

-- Top 3 products within each category
WITH p AS (SELECT pr.category,pr.product_id,pr.product_name,SUM(oi.quantity*pr.unit_price) revenue
 FROM orders o JOIN order_items oi USING(order_id) JOIN products pr USING(product_id)
 WHERE o.order_status='Delivered' GROUP BY 1,2,3),
 r AS (SELECT *,ROW_NUMBER() OVER(PARTITION BY category ORDER BY revenue DESC) rn FROM p)
SELECT * FROM r WHERE rn<=3 ORDER BY category,rn;

-- Order status distribution
SELECT order_status,COUNT(*) order_count,
 ROUND(100.0*COUNT(*)/SUM(COUNT(*)) OVER(),2) pct_orders
FROM orders GROUP BY order_status ORDER BY order_count DESC;
