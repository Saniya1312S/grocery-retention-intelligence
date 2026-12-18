-- Notebook reference: Step 6 (Sales analysis - SQL)
-- Creates the unified `sales` view and computes overall, period, category, and store KPIs.

CREATE OR REPLACE VIEW sales AS
SELECT t.household_key, t.basket_id, t.day, t.store_id, t.product_id,
       t.sales_value,
       -(t.retail_disc + t.coupon_disc + t.coupon_match_disc) AS discount,
       p.department, p.commodity_desc
FROM transaction_data t
LEFT JOIN product p USING (product_id);

-- Overall KPIs
SELECT ROUND(SUM(sales_value), 2) AS total_sales,
       COUNT(DISTINCT basket_id) AS baskets,
       COUNT(DISTINCT household_key) AS households,
       ROUND(SUM(sales_value) / COUNT(DISTINCT basket_id), 2) AS avg_basket_value,
       ROUND(SUM(discount), 2) AS total_discount
FROM sales;

-- Sales by 30-day period
SELECT (day - 1) // 30 + 1 AS period,
       COUNT(DISTINCT day) AS days_in_period,
       ROUND(SUM(sales_value), 2) AS sales,
       COUNT(DISTINCT basket_id) AS baskets,
       COUNT(DISTINCT household_key) AS active_households,
       ROUND(SUM(sales_value) / COUNT(DISTINCT basket_id), 2) AS avg_basket_value
FROM sales
GROUP BY 1
ORDER BY 1;

-- Sales by department and category
SELECT department, commodity_desc,
       ROUND(SUM(sales_value), 2) AS sales,
       COUNT(DISTINCT basket_id) AS baskets,
       ROUND(SUM(discount), 2) AS discount
FROM sales
GROUP BY 1, 2
ORDER BY sales DESC, department, commodity_desc;

-- Sales by store
SELECT store_id,
       ROUND(SUM(sales_value), 2) AS sales,
       COUNT(DISTINCT basket_id) AS baskets
FROM sales
GROUP BY 1
ORDER BY sales DESC, store_id;
