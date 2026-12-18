-- Notebook reference: Step 11 (Recommendations: categories bought together)
-- Builds basket_items excluding fuel, misc, alcohol, and tobacco, then computes support, confidence, and lift.
-- Replace :cutoff with max_day - 90, :n_baskets with training basket count, and :min_pairs with max(20, int(n_baskets * 0.001)).

CREATE OR REPLACE TABLE basket_items AS
SELECT DISTINCT household_key, basket_id, day, commodity_desc AS item
FROM sales
WHERE commodity_desc IS NOT NULL
  AND TRIM(commodity_desc) <> ''
  AND commodity_desc NOT IN ('NO COMMODITY DESCRIPTION', 'COUPON/MISC ITEMS', 'UNKNOWN')
  AND department NOT IN ('KIOSK-GAS', 'MISC SALES TRAN')
  AND commodity_desc NOT LIKE '%BEER%'
  AND commodity_desc NOT LIKE '%LIQUOR%'
  AND commodity_desc NOT LIKE '%WINE%'
  AND commodity_desc NOT LIKE '%CIGAR%'
  AND commodity_desc NOT LIKE '%TOBACCO%';

WITH train AS (SELECT * FROM basket_items WHERE day <= :cutoff),
item_count AS (SELECT item, COUNT(*) AS n FROM train GROUP BY 1),
pairs AS (
  SELECT a.item AS item_a, b.item AS item_b, COUNT(*) AS together
  FROM train a
  JOIN train b ON a.basket_id = b.basket_id AND a.item <> b.item
  GROUP BY 1, 2
  HAVING COUNT(*) >= :min_pairs
)
SELECT item_a, item_b, together,
       together / :n_baskets.0 AS support,
       together * 1.0 / ca.n AS confidence,
       (together * 1.0 / ca.n) / (cb.n * 1.0 / :n_baskets) AS lift
FROM pairs
JOIN item_count ca ON ca.item = item_a
JOIN item_count cb ON cb.item = item_b
ORDER BY lift DESC, together DESC, item_a, item_b;
