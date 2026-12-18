# Reproducibility Report

This document records the comparison between the earlier Colab outputs (`Drive OUTPUTS_FOLDER`) and the deterministic headless execution of [notebooks/grocery_analytics_final.ipynb](../notebooks/grocery_analytics_final.ipynb) against the read-only raw dunnhumby CSVs (`Drive RAW_DATA_FOLDER`).

## 1. Deterministic Source of Truth
To guarantee 100% reproducible outputs across Colab, local, and CI runs, deterministic `ORDER BY` clauses were added to:
- **Step 7 (`rfm`):** `ORDER BY household_key` (prevents quartile tie-breaking drift in `pd.qcut(rank(method='first'))`)
- **Step 6 (`kpi_category`):** `ORDER BY sales DESC, department, commodity_desc`
- **Step 6 (`kpi_store`):** `ORDER BY sales DESC, store_id`

The full raw-data notebook was executed **twice** (`Run 1` and `Run 2`). All 17 aggregated CSV files were **byte-for-byte identical** between `Run 1` and `Run 2`. The deterministic rerun output was copied into `data/output_aggregated/` and is the **single source of truth** used across all dashboards, README, and PRD tables.

## 2. Comparison vs Earlier Drive Outputs (17 Aggregated Tables)

| Output File | Status vs Earlier Drive Run | Deterministic Rerun (`Run 1 == Run 2`) | Notes |
|---|---|---|---|
| `ab_test_plan.csv` | Exact Match | Byte-identical | 6 rows x 2 cols |
| `buy_again_results.csv` | Exact Match | Byte-identical | 2 rows x 2 cols (63.3% vs 56.7% precision@5) |
| `campaign_results.csv` | Exact Match | Byte-identical | 58 rows x 6 cols |
| `churn_model_results.csv` | Exact Match | Byte-identical | 2 rows x 6 cols (ROC AUC 0.843 vs 0.763) |
| `cleaning_log.csv` | Exact Match | Byte-identical | 12 rows x 3 cols |
| `cohort_retention.csv` | Exact Match | Byte-identical | 166 rows x 5 cols |
| `coupon_redemption.csv` | Exact Match | Byte-identical | 30 rows x 4 cols |
| `discount_by_category.csv` | Exact Match | Byte-identical | 15 rows x 3 cols |
| `key_metrics.csv` | Exact Match | Byte-identical | 15 rows x 2 cols |
| `kpi_overall.csv` | Exact Match | Byte-identical | 1 row x 5 cols |
| `kpi_period.csv` | Exact Match | Byte-identical | 24 rows x 6 cols |
| `recommendation_results.csv` | Exact Match | Byte-identical | 2 rows x 2 cols (55.0% vs 52.5% hit rate@5) |
| `recommendation_rules.csv` | Exact Match | Byte-identical | 18,632 rows x 6 cols |
| `segment_summary.csv` | **Tie-Break Shift** | Byte-identical | Champions: 775 (31.0% hh, 60.2% sales) vs 770 (30.8% hh, 59.7% sales) in earlier Drive run due to missing `ORDER BY household_key` |
| `discount_by_segment.csv` | **Tie-Break Shift** | Byte-identical | Reflects the 5-household boundary shift in `segment_summary.csv` |
| `kpi_category.csv` | **Tie-Order Only** | Byte-identical | 4 tied-sales rows ordered differently before secondary `ORDER BY department, commodity_desc` was added |
| `kpi_store.csv` | **Tie-Order Only** | Byte-identical | 5 tied-sales rows ($3.29 and $1.00) ordered differently before secondary `ORDER BY store_id` was added |

## 3. Independent Plain-Pandas Check & Basket Count Reconciliation (276,484 vs 275,892)
An independent plain-pandas script (no DuckDB) executed against raw `transaction_data.csv` confirmed exact agreement with `kpi_overall.csv` and `key_metrics.csv`:
- **Raw rows vs cleaned rows:** `2,595,732` raw rows -> `2,581,333` cleaned rows (**14,399** zero-quantity and zero-sales void lines removed per `cleaning_log.csv`).
- **Raw baskets vs cleaned baskets:** `276,484` distinct `basket_id`s in raw `transaction_data.csv` -> **275,892** distinct `basket_id`s after cleaning. The **592-basket difference** occurs because those 592 baskets consisted *exclusively* of zero-quantity and zero-sales lines that were dropped during Step 3 cleaning.
- **Plain-pandas headline totals:** `total_sales = $8,057,463.08`, `households = 2,500`, `avg_basket_value = $29.21`, `total_discount = $1,438,191.84`, `discount_pct = 15.1%` — all matching `kpi_overall.csv` and `key_metrics.csv` exactly.
