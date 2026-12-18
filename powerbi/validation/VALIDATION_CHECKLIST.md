# Power BI Validation Checklist

After building all three pages in Power BI Desktop, compare every card, chart, and table against `validation_values.csv`.

## Step-by-Step Verification
1. **Page 1 (Sales Overview):**
   - Check the 4 KPI cards: `Total Sales` (`$8,057,463.08`), `Baskets` (`275,907`), `Avg Basket Value` (`$29.20`), `Discount Rate` (`15.2%`).
   - Check the Sales Trend line chart: confirm Periods `1–4` and partial Period `24` are excluded (`19` complete 30-day periods from Period 5 to Period 23).
   - Check the Segment bar chart: confirm `Champions` = `60.2%` of sales.
   - Check Top 10 Categories: confirm `KIOSK-GAS` and `MISC SALES TRAN` are excluded (`SOFT DRINKS` leads).
2. **Page 2 (Customers & Marketing):**
   - Check the 4 KPI cards: `High Risk Households` (`225`), `Medium Risk Households` (`449`), `Dormant Households` (`255`), `Coupon Redemption Rate` (`12.3%` across `30` campaigns).
   - Check Model vs Rule chart: confirm ROC AUC displays **`0.843`** vs **`0.763`** (3 decimals, NOT percentages) and Top-10% Precision displays `47.4%` vs `42.8%`.
   - Check Cohort Matrix: confirm Cohorts `1–4` and `periods_later` `0–8` match `77%–100%`.
   - Check Campaign chart: confirm `Targeted` averages `\$10.38` before vs `\$10.48` during, and `Not targeted` averages `\$4.40` before vs `\$4.52` during (comparison only, not causal proof).
3. **Page 3 (Product Recommendations & A/B Plan):**
   - Check Recommendation chart: `Popularity Hit Rate` = `55.0%`, `Rules Hit Rate` = `52.5%`, `Most Popular Precision@5` = `75.8%`, `Buy Again Precision@5` = `79.5%`.
   - Check Discount by Segment: range is **`15.9%` to `17.4%`**.
   - Check A/B Plan Card: `329` Treatment, `345` Control, Baseline = `32.6%`, MDE = `10.1 pp`.
4. **Sign-Off:** Once every value matches `validation_values.csv`, export screenshots to `powerbi/screenshots/` and save `powerbi/GroceryRetention.pbix`.
