-- Monthly revenue and profit for delivered orders
WITH base AS (SELECT o.order_id,o.order_date,oi.sales,oi.profit FROM orders o JOIN order_items oi USING(order_id) WHERE o.status='Delivered')
SELECT DATE_TRUNC('month',order_date)::date AS month,ROUND(SUM(sales)::numeric,2) revenue,ROUND(SUM(profit)::numeric,2) profit,ROUND(100*SUM(profit)/NULLIF(SUM(sales),0),2) margin_pct FROM base GROUP BY 1 ORDER BY 1;

-- Rank products by profit within category
SELECT category,product_id,profit,DENSE_RANK() OVER(PARTITION BY category ORDER BY profit DESC) category_rank FROM (SELECT p.category,p.product_id,SUM(i.profit) profit FROM products p JOIN order_items i USING(product_id) GROUP BY 1,2) q;

-- Customer segment performance
SELECT c.segment,COUNT(DISTINCT o.customer_id) customers,ROUND(SUM(i.sales)::numeric,2) revenue,ROUND(AVG(i.sales)::numeric,2) avg_line_sales FROM customers c JOIN orders o USING(customer_id) JOIN order_items i USING(order_id) WHERE o.status='Delivered' GROUP BY c.segment ORDER BY revenue DESC;
