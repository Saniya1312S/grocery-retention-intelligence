-- Notebook reference: Step 7 (Feature engineering)
-- Builds one row of behaviour facts per household.
-- Replace :max_day with MAX(day) from sales.

WITH b AS (
  SELECT household_key, basket_id, MIN(day) AS day,
         SUM(sales_value) AS value, SUM(discount) AS discount
  FROM sales
  GROUP BY 1, 2
),
c AS (
  SELECT household_key, COUNT(DISTINCT commodity_desc) AS categories_bought
  FROM sales
  GROUP BY 1
)
SELECT b.household_key,
       :max_day - MAX(day) AS recency_days,
       COUNT(*) AS baskets,
       ROUND(SUM(value), 2) AS total_spend,
       ROUND(AVG(value), 2) AS avg_basket_value,
       ROUND((MAX(day) - MIN(day)) * 1.0 / NULLIF(COUNT(DISTINCT day) - 1, 0), 1) AS avg_gap_days,
       ROUND(SUM(discount) / NULLIF(SUM(value) + SUM(discount), 0), 3) AS discount_share,
       ANY_VALUE(c.categories_bought) AS categories_bought
FROM b
JOIN c USING (household_key)
GROUP BY b.household_key
ORDER BY b.household_key;
