# KPI Definitions

| KPI | Formula / SQL Definition | Scope & Notes |
|---|---|---|
| **Total Sales** | `SUM(sales_value)` | Net sales after retail and manufacturer discounts across cleaned `transaction_data`. |
| **Baskets** | `COUNT(DISTINCT basket_id)` | Unique shopping trips across all stores (**275,907**). |
| **Average Basket Value** | `SUM(sales_value) / COUNT(DISTINCT basket_id)` | Net spend per trip (\$29.20 overall). |
| **Total Discount** | `-(retail_disc + coupon_disc + coupon_match_disc)` | Positive dollar amount of price reductions applied (\$1,448,522.19). |
| **Discount Rate (%)** | `100 * SUM(discount) / (SUM(sales_value) + SUM(discount))` | Discounts as a share of pre-discount shelf value (**15.2%** overall). |
| **30-Day Period** | `(day - 1) // 30 + 1` | Groups dataset days into 30-day windows. Periods 1-4 reflect gradual onboarding; period 24 is partial. |
| **Cohort Retention (%)** | `100.0 * active_households_in_period / cohort_size` | Cohort = first 30-day period a household appears. |
| **30-Day No-Purchase Risk** | `1` if `0` purchases in `(snapshot_day, snapshot_day + 30]`, else `0` | Evaluated only for households active in the prior 60 days (`days_since_last <= 60`). |
| **ROC AUC** | Area under the Receiver Operating Characteristic curve | Measures ranking quality (`0.5` = random, `1.0` = perfect). |
| **Precision in Top 10%** | `actual_positives_in_top_10pct / count_in_top_10pct` | Share of the highest-risk 10% who truly had no purchase in the next 30 days (47.4% for model vs 42.8% baseline). |
| **Lift vs Random** | `precision_top_10pct / overall_positive_rate` | How many times better than random targeting (3.7x). |
| **Hit Rate@5** | Share of test households buying at least 1 of 5 suggested new categories | Evaluated on the final 90 days (`cutoff = max_day - 90`), excluding fuel, misc, alcohol, tobacco. |
| **Precision@5** | Average share of 5 suggested categories purchased in the test window | Used for the "Buy Again" vs "Most Popular 5" replenishment test (79.5% vs 75.8%). |
| **Coupon Redemption (%)** | `100.0 * COUNT(DISTINCT redeeming_households) / COUNT(DISTINCT targeted_households)` | Computed per campaign and overall (12.3% across targeted pairs). |
