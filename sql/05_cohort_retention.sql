-- Notebook reference: Step 8 (Cohort retention)
-- Tracks the percentage of each first-seen 30-day cohort returning in subsequent periods.
-- Replace :last_full_period with MAX(day) // 30.

WITH activity AS (
  SELECT DISTINCT household_key, (day - 1) // 30 + 1 AS period
  FROM sales
),
first_seen AS (
  SELECT household_key, MIN(period) AS cohort
  FROM activity
  GROUP BY 1
),
sizes AS (
  SELECT cohort, COUNT(*) AS cohort_size
  FROM first_seen
  GROUP BY 1
)
SELECT f.cohort,
       a.period - f.cohort AS periods_later,
       s.cohort_size,
       COUNT(*) AS active,
       ROUND(100.0 * COUNT(*) / s.cohort_size, 1) AS retention_pct
FROM activity a
JOIN first_seen f USING (household_key)
JOIN sizes s ON s.cohort = f.cohort
WHERE a.period <= :last_full_period
GROUP BY 1, 2, 3
ORDER BY 1, 2;
