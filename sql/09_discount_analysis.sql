-- Notebook reference: Step 13A (Discount analysis)
-- Computes discount as % of pre-discount value by RFM segment and top 15 grocery categories.

-- Discount % by RFM segment (fuel and misc excluded)
SELECT g.segment,
       ROUND(100 * SUM(s.discount) / SUM(s.sales_value + s.discount), 1) AS discount_pct
FROM sales s
JOIN segments_df g USING (household_key)
WHERE s.department NOT IN ('KIOSK-GAS', 'MISC SALES TRAN')
GROUP BY 1
ORDER BY discount_pct DESC;

-- Discount % for top 15 grocery categories by sales
SELECT commodity_desc,
       ROUND(SUM(sales_value), 2) AS sales,
       ROUND(100 * SUM(discount) / NULLIF(SUM(sales_value + discount), 0), 1) AS discount_pct
FROM sales
WHERE department NOT IN ('KIOSK-GAS', 'MISC SALES TRAN')
GROUP BY 1
ORDER BY sales DESC
LIMIT 15;
