# Number Audit

Every quantitative figure cited in `README.md`, `docs/PRD.md`, dashboards, and supporting documentation is traced below to its exact deterministic source file and column in `data/output_aggregated/`.

| Metric / Claim | Value Cited | Source CSV (`data/output_aggregated/`) | Column / Filter |
|---|---|---|---|
| Total net sales | \$8,057,463.08 (\$8.06M) | `kpi_overall.csv` | `total_sales` |
| Total baskets | 275,892 (275.9K) | `kpi_overall.csv` | `baskets` |
| Total frequent-shopper households | 2,500 | `kpi_overall.csv` | `households` |
| Average basket value | \$29.21 | `kpi_overall.csv` | `avg_basket_value` |
| Total discounts | \$1,438,191.84 (\$1.44M) | `kpi_overall.csv` | `total_discount` |
| Discounts as % of pre-discount sales | 15.1% | `key_metrics.csv` | `value` (`metric = Discounts as % of sales before discount`) |
| Top 20% households share of sales | 53.0% | `key_metrics.csv` | `value` (`metric = % of sales from top 20% of households`) |
| Champions households / % / sales % | 775 / 31.0% / 60.2% | `segment_summary.csv` | `households`, `household_pct`, `sales_pct` (`segment = Champions`) |
| High value, slipping households / % / sales % | 396 / 15.8% / 20.9% | `segment_summary.csv` | `households`, `household_pct`, `sales_pct` (`segment = High value, slipping`) |
| Low engagement households / % / sales % | 770 / 30.8% / 8.0% | `segment_summary.csv` | `households`, `household_pct`, `sales_pct` (`segment = Low engagement`) |
| Recent, low frequency households / % / sales % | 356 / 14.2% / 6.9% | `segment_summary.csv` | `households`, `household_pct`, `sales_pct` (`segment = Recent, low frequency`) |
| Frequent households / % / sales % | 203 / 8.1% / 4.0% | `segment_summary.csv` | `households`, `household_pct`, `sales_pct` (`segment = Frequent`) |
| High-risk / Medium-risk / Low-risk households | 225 / 449 / 1,571 | `risk_summary.csv` | `SUM(households)` grouped by `risk_level` |
| Dormant households (60+ days inactive) | 255 | `key_metrics.csv` | `value` (`metric = Dormant households (no purchase in 60+ days)`) |
| Test-set 30-day no-purchase rate | 12.8% | `key_metrics.csv` | `value` (`metric = % of test rows with no purchase in next 30 days`) |
| Risk model vs recency rule ROC AUC | 0.843 vs 0.763 | `churn_model_results.csv` | `roc_auc` |
| Risk model vs recency rule average precision | 0.418 vs 0.343 | `churn_model_results.csv` | `average_precision` |
| Risk model vs recency rule top-10% precision | 47.4% vs 42.8% | `churn_model_results.csv` | `precision_top_10pct` (multiplied by 100) |
| At-risk cases captured in top 10% | 37.0% vs 33.3% | `churn_model_results.csv` | `capture_top_10pct` (multiplied by 100) |
| Model lift over random contact | 3.7x (3.702) | `churn_model_results.csv` | `lift_vs_random` |
| Coupon redemption rate | 12.3% | `key_metrics.csv` | `value` (`metric = Coupon redemption % (household-campaign targets)`) |
| Campaigns analysed / higher targeted change | 29 / 16 | `key_metrics.csv` | `value` (`Campaigns analysed`, `Campaigns where targeted spend changed more than non-targeted`) |
| Popularity vs rules hit rate@5 | 55.0% vs 52.5% | `recommendation_results.csv` | `hit_rate_at_5` (multiplied by 100) |
| Buy again vs most popular precision@5 | 79.5% vs 75.8% | `buy_again_results.csv` | `precision_at_5_pct` |
| Discount % by segment (range) | 15.8% to 17.3% | `discount_by_segment.csv` | `discount_pct` |
| A/B test treatment / control sizes | 329 / 345 | `ab_test_plan.csv` | `value` (`Treatment households`, `Control households`) |
| A/B baseline no-purchase rate | 31.9% | `ab_test_plan.csv` | `value` (`Expected rate without action %`) |
| A/B smallest detectable difference | 10.1 percentage points | `ab_test_plan.csv` | `value` (`Smallest detectable difference (percentage points)`) |
| Cleaning: coupon duplicates removed | 5,164 | `cleaning_log.csv` | `rows` (`table = coupon`) |
| Cleaning: zero qty & zero sales removed | 14,399 | `cleaning_log.csv` | `rows` (`action = lines with zero quantity and zero sales removed`) |
| Cleaning: qty > 100 flagged (kept) | 23,136 | `cleaning_log.csv` | `rows` (`action = lines with quantity above 100 (kept, flagged)`) |
| Cleaning: fuel/misc lines flagged (kept) | 28,052 | `cleaning_log.csv` | `rows` (`action = fuel or miscellaneous lines (kept, flagged)`) |
| Cleaning: empty product text -> UNKNOWN | 15 | `cleaning_log.csv` | `rows` (`empty department/commodity_desc set to UNKNOWN`) |
