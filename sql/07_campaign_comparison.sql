-- Notebook reference: Step 10 (Campaigns: targeted vs non-targeted)
-- Compares average daily spend 56 days before vs during each campaign (comparison only, not causal proof).
-- Replace :max_day with MAX(day) from sales.

WITH households AS (SELECT DISTINCT household_key FROM transaction_data),
c AS (
  SELECT campaign, description, start_day, end_day
  FROM campaign_desc
  WHERE start_day > 56 AND end_day <= :max_day
),
grid AS (
  SELECT c.*, h.household_key,
         CASE WHEN t.household_key IS NULL THEN 'Not targeted' ELSE 'Targeted' END AS grp
  FROM c
  CROSS JOIN households h
  LEFT JOIN (SELECT DISTINCT campaign, household_key FROM campaign_table) t
    ON t.campaign = c.campaign AND t.household_key = h.household_key
),
daily AS (
  SELECT household_key, day, SUM(sales_value) AS sales
  FROM sales
  GROUP BY 1, 2
),
spend AS (
  SELECT g.campaign, g.description, g.grp, g.household_key,
         COALESCE(SUM(CASE WHEN d.day < g.start_day THEN d.sales END), 0) / 56.0 AS before_daily,
         COALESCE(SUM(CASE WHEN d.day >= g.start_day THEN d.sales END), 0)
             / (g.end_day - g.start_day + 1) AS during_daily
  FROM grid g
  LEFT JOIN daily d ON d.household_key = g.household_key
       AND d.day BETWEEN g.start_day - 56 AND g.end_day
  GROUP BY g.campaign, g.description, g.grp, g.household_key, g.start_day, g.end_day
)
SELECT campaign, description, grp AS customer_group, COUNT(*) AS households,
       ROUND(AVG(before_daily), 2) AS avg_daily_spend_before,
       ROUND(AVG(during_daily), 2) AS avg_daily_spend_during
FROM spend
GROUP BY 1, 2, 3
ORDER BY 1, 3;

-- Coupon redemption rate by campaign
SELECT t.campaign,
       COUNT(DISTINCT t.household_key) AS targeted_households,
       COUNT(DISTINCT r.household_key) AS redeeming_households,
       ROUND(100.0 * COUNT(DISTINCT r.household_key) / COUNT(DISTINCT t.household_key), 1) AS redemption_rate_pct
FROM campaign_table t
LEFT JOIN coupon_redempt r
  ON r.campaign = t.campaign AND r.household_key = t.household_key
GROUP BY 1
ORDER BY 1;
