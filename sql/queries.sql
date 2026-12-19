-- Import data/supply_chain_orders.csv into supply_chain_orders first.

-- Executive KPIs
SELECT COUNT(*) AS total_orders,
       SUM(revenue) AS total_revenue,
       AVG(revenue) AS average_order_value,
       SUM(quantity) AS units_sold,
       AVG(CASE WHEN late_delivery = 1 THEN 1.0 ELSE 0.0 END) * 100
           AS late_delivery_rate_pct
FROM supply_chain_orders;

-- Monthly revenue trend
SELECT EXTRACT(YEAR FROM order_date) AS order_year,
       EXTRACT(MONTH FROM order_date) AS order_month,
       SUM(revenue) AS monthly_revenue,
       COUNT(*) AS order_count
FROM supply_chain_orders
GROUP BY EXTRACT(YEAR FROM order_date), EXTRACT(MONTH FROM order_date)
ORDER BY order_year, order_month;

-- Product/category contribution
SELECT category, product, SUM(revenue) AS revenue, SUM(quantity) AS units_sold
FROM supply_chain_orders
GROUP BY category, product
ORDER BY revenue DESC;

-- Regional delivery performance
SELECT region, COUNT(*) AS orders,
       AVG(CASE WHEN late_delivery = 1 THEN 1.0 ELSE 0.0 END) * 100
           AS late_delivery_rate_pct
FROM supply_chain_orders
GROUP BY region
ORDER BY late_delivery_rate_pct DESC;

-- Replenishment candidates: illustrative threshold only
SELECT product, AVG(inventory_on_hand) AS avg_stock,
       SUM(quantity) AS units_ordered
FROM supply_chain_orders
GROUP BY product
HAVING AVG(inventory_on_hand) < 40
ORDER BY units_ordered DESC;
