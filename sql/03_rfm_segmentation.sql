-- Notebook reference: Step 7 (Customer segments - RFM)
-- Extracts Recency (days since last purchase), Frequency (baskets), and Monetary (total spend) per household.
-- Replace :max_day with MAX(day) from sales.

SELECT household_key,
       :max_day - MAX(day) AS recency_days,
       COUNT(DISTINCT basket_id) AS frequency,
       SUM(sales_value) AS monetary
FROM sales
GROUP BY household_key
ORDER BY household_key;
