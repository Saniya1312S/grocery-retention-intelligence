-- Notebook reference: Step 9 (Churn risk: snapshot features and 30-day label)
-- Leakage-free snapshot: features from the past 180 days (day <= :snapshot_day),
-- label = 1 if no purchase in (:snapshot_day, :snapshot_day + 30], restricted to active households (<= 60d).

WITH past AS (
  SELECT household_key,
         :snapshot_day - MAX(day) AS days_since_last,
         COUNT(DISTINCT basket_id) AS baskets_180d,
         COUNT(DISTINCT CASE WHEN day > :snapshot_day - 30 THEN basket_id END) AS baskets_30d,
         SUM(sales_value) AS spend_180d,
         SUM(CASE WHEN day > :snapshot_day - 30 THEN sales_value ELSE 0 END) AS spend_30d,
         SUM(sales_value) / COUNT(DISTINCT basket_id) AS avg_basket_value,
         SUM(discount) / NULLIF(SUM(sales_value) + SUM(discount), 0) AS discount_share
  FROM sales
  WHERE day <= :snapshot_day AND day > :snapshot_day - 180
  GROUP BY household_key
),
future AS (
  SELECT DISTINCT household_key
  FROM sales
  WHERE day > :snapshot_day AND day <= :snapshot_day + 30
)
SELECT p.*, :snapshot_day AS snapshot_day,
       CASE WHEN f.household_key IS NULL THEN 1 ELSE 0 END AS no_purchase_next_30d
FROM past p
LEFT JOIN future f USING (household_key)
WHERE p.days_since_last <= 60
ORDER BY p.household_key;
