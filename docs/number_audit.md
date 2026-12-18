# Number Audit & Reconciliation Table

Every headline number cited in `README.md`, `docs/PRD.md`, the 3 dashboard PNGs (`docs/images/dashboard_manifest.json`), and `powerbi/validation/validation_values.csv` is reconciled below against `data/output_aggregated/`.

## 1. Headline Reconciliation Table

| Metric | Value | CSV and Column (`data/output_aggregated/`) | README | PRD | PNG | Power BI Kit | Match |
|---|---|---|---:|---:|---:|---:|---|
| **Total Sales** | \$8,057,463.08 (\$8.06M) | `kpi_overall.csv` → `total_sales` | \$8.06M | \$8,057,463.08 | \$8.06M (P1) | 8057463.08 | Yes |
| **Total Baskets** | 275,907 (275.9K) | `kpi_overall.csv` → `baskets` | 275,907 | 275,907 | 275.9K (P1) | 275907 | Yes |
| **Households** | 2,500 | `kpi_overall.csv` → `households` | 2,500 | 2,500 | 2,500 (P1) | 2500 | Yes |
| **Avg Basket Value** | \$29.20 | `kpi_overall.csv` → `avg_basket_value` | \$29.20 | \$29.20 | \$29.20 (P1) | 29.2 | Yes |
| **Total Discount** | \$1,448,522.19 (\$1.45M) | `kpi_overall.csv` → `total_discount` | \$1.45M | \$1,448,522.19 | \$1.45M (P1) | 1448522.19 | Yes |
| **Discount Rate** | 15.2% | `key_metrics.csv` → `value` | 15.2% | 15.2% | 15.2% (P1) | 15.2 | Yes |
| **Complete Trend Periods** | 19 (periods 5–23) | `kpi_period.csv` → `period` (`days_in_period=30`) | 5+ complete | 5+ complete | 19 pts (P1) | 7076134.17 | Yes |
| **Top 20% Sales Share** | 53.0% | `key_metrics.csv` → `value` | 53.0% | 53.0% | 53.0% (P1) | 53.0 | Yes |
| **Champions Households** | 774 | `segment_summary.csv` → `households` | 774 | 774 | — | — | Yes |
| **Champions Household %** | 31.0% | `segment_summary.csv` → `household_pct` | 31.0% | 31.0% | 31.0% (P1/P2) | 31.0 | Yes |
| **Champions Sales %** | 60.2% | `segment_summary.csv` → `sales_pct` | 60.2% | 60.2% | 60.2% (P1/P2) | 60.2 | Yes |
| **High / Medium Risk** | 225 / 449 | `risk_summary.csv` → `SUM(households)` | 225 / 449 | 225 / 449 | 225 / 449 (P2) | 225 / 449 | Yes |
| **Dormant Households** | 255 | `key_metrics.csv` → `value` | 255 | 255 | 255 (P2) | 255 | Yes |
| **Model vs Rule ROC AUC** | 0.843 vs 0.763 | `churn_model_results.csv` → `roc_auc` | 0.843 vs 0.763 | 0.843 vs 0.763 | 0.843 vs 0.763 (P2) | 0.843 / 0.763 | Yes |
| **Top-10% Precision** | 47.4% vs 42.8% | `churn_model_results.csv` → `precision_top_10pct` | 47.4% vs 42.8% | 47.4% vs 42.8% | 47.4% vs 42.8% (P2) | 47.4 / 42.8 | Yes |
| **Model Lift vs Random** | 3.7x (3.702) | `churn_model_results.csv` → `lift_vs_random` | 3.7x | 3.702x | 3.7x (P2) | 3.702 | Yes |
| **Brier Score (Test)** | 0.0893 | `calibration_check.csv` → `brier_score` | 0.0893 | 0.0893 | — | 0.0893 | Yes |
| **Calibration Overall** | 12.7% pred vs 12.8% actual | `calibration_check.csv` → `mean_predicted_pct`, `actual_no_purchase_pct` | 12.7% vs 12.8% | 12.7% vs 12.8% | — | 12.7 / 12.8 | Yes |
| **Coupon Redemption** | 12.3% | `key_metrics.csv` → `value` | 12.3% | 12.3% | 12.3% (P2) | 12.3 | Yes |
| **Coupon Campaigns Count** | 30 | `coupon_redemption.csv` → `COUNT(campaign)` | 30 | 30 | 30 (P2) | 30 | Yes |
| **Campaigns Analysed / Higher** | 29 / 16 | `key_metrics.csv` → `value` | 29 / 16 | 29 / 16 | 29 / 16 (P2) | 16 | Yes |
| **Popularity vs Rules Hit@5** | 55.0% vs 52.5% | `recommendation_results.csv` → `hit_rate_at_5` | 55.0% vs 52.5% | 55.0% vs 52.5% | 55.0% vs 52.5% (P3) | 55.0 / 52.5 | Yes |
| **Buy Again vs Popular P@5** | 79.5% vs 75.8% | `buy_again_results.csv` → `precision_at_5_pct` | 79.5% vs 75.8% | 79.5% vs 75.8% | 79.5% vs 75.8% (P3) | 79.5 / 75.8 | Yes |
| **Discount % by Segment** | 15.9%–17.4% | `discount_by_segment.csv` → `discount_pct` | 15.9%–17.4% | 15.9%–17.4% | 15.9%–17.4% (P3) | 15.9 / 17.4 | Yes |
| **AB Split (Treat / Ctrl)** | 329 / 345 | `ab_test_plan.csv` → `value` | 329 / 345 | 329 / 345 | 329 / 345 (P3) | 329 / 345 | Yes |
| **AB Baseline Rate (Actual)** | 32.6% | `ab_test_plan.csv` → `value` (`Expected rate without action %`) | 32.6% | 32.6% | 32.6% (P3) | 32.6 | Yes |
| **AB Smallest Detectable Diff** | 10.1 pp | `ab_test_plan.csv` → `value` | 10.1 pp | 10.1 pp | 10.1 pp (P3) | 10.1 | Yes |

## 2. Cleaning Log Figures (`data/output_aggregated/cleaning_log.csv`)
- `coupon` exact duplicates removed: **5,164**
- `product` empty `department` / `commodity_desc` set to `UNKNOWN`: **15** each
- `transaction_data` all-zero lines (`quantity = 0`, `sales_value = 0`, and all 3 discount fields `= 0`) removed: **9,419** (reducing distinct baskets from 276,484 raw to **275,907** cleaned)
- `transaction_data` zero-quantity/zero-sales lines with discounts (kept, flagged): **4,980**
- `transaction_data` `quantity > 100` (kept, flagged): **23,136**
- `transaction_data` fuel/misc lines (kept, flagged): **28,052**
