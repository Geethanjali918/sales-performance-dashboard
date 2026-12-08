-- 1. Overall performance
SELECT COUNT(*) AS orders, SUM(sales) AS total_sales, ROUND(AVG(sales)) AS avg_order FROM sales;
-- 2. Sales by month
SELECT substr(order_date,1,7) AS month, SUM(sales) AS total_sales FROM sales GROUP BY month ORDER BY month;
-- 3. Sales by region
SELECT region, SUM(sales) AS total_sales FROM sales GROUP BY region ORDER BY total_sales DESC;
-- 4. Sales by product
SELECT product, SUM(quantity) AS units, SUM(sales) AS total_sales FROM sales GROUP BY product ORDER BY total_sales DESC;
-- 5. Best product in each region
SELECT region, product, total FROM (
  SELECT region, product, SUM(sales) AS total,
         RANK() OVER (PARTITION BY region ORDER BY SUM(sales) DESC) AS rnk
  FROM sales GROUP BY region, product) AS ranked
WHERE rnk = 1;
