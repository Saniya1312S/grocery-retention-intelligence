-- Notebook reference: Step 6 (Simple SQL questions)
-- Four business questions demonstrating JOIN, RANK() window function, CTE + LAG(), and repeat rate.

-- 1. GROUP BY + JOIN: top 10 grocery categories (fuel and misc excluded)
SELECT p.commodity_desc, ROUND(SUM(t.sales_value), 2) AS sales
FROM transaction_data t
JOIN product p USING (product_id)
WHERE p.department NOT IN ('KIOSK-GAS', 'MISC SALES TRAN')
GROUP BY 1
ORDER BY sales DESC
LIMIT 10;

-- 2. Window function RANK: top 10 households by total spend
SELECT household_key, ROUND(SUM(sales_value), 2) AS spend,
       RANK() OVER (ORDER BY SUM(sales_value) DESC) AS spend_rank
FROM transaction_data
GROUP BY 1
ORDER BY spend_rank
LIMIT 10;

-- 3. CTE + LAG: period-over-period sales change across 30-day periods
WITH p AS (
  SELECT (day - 1) // 30 + 1 AS period, ROUND(SUM(sales_value), 2) AS sales
  FROM transaction_data
  GROUP BY 1
)
SELECT period, sales,
       ROUND(sales - LAG(sales) OVER (ORDER BY period), 2) AS change_from_prev
FROM p
ORDER BY period;

-- 4. Repeat rate: households with 2 or more baskets
WITH b AS (
  SELECT household_key, COUNT(DISTINCT basket_id) AS baskets
  FROM transaction_data
  GROUP BY 1
)
SELECT COUNT(*) AS households,
       SUM(CASE WHEN baskets >= 2 THEN 1 ELSE 0 END) AS repeat_households,
       ROUND(100.0 * SUM(CASE WHEN baskets >= 2 THEN 1 ELSE 0 END) / COUNT(*), 1) AS repeat_pct
FROM b;
