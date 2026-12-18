# Reproducibility Report

This document records the comparison between the existing Colab outputs (`G:\My Drive\Grocery_Retail_Analytics\data\outputs`) and a fresh headless execution of [notebooks/grocery_analytics_final.ipynb](../notebooks/grocery_analytics_final.ipynb) against the read-only raw dunnhumby CSVs (`G:\My Drive\Grocery_Retail_Analytics\data\raw`).

## 1. Execution Summary
- **Synthetic Sample Run (`data/sample`):** Passed end-to-end via `nbconvert --execute` (exit code 0), including all self-check assertions.
- **Full Raw Dataset Run (`RAW_DATA_FOLDER`):** Passed end-to-end via `nbconvert --execute` (exit code 0).

## 2. Table-by-Table Comparison (17 Aggregated Tables)

| Output File | Status | Notes |
|---|---|---|
| `ab_test_plan.csv` | **Exact Match** | 6 rows x 2 cols |
| `buy_again_results.csv` | **Exact Match** | 2 rows x 2 cols (63.3% vs 56.7% precision@5) |
| `campaign_results.csv` | **Exact Match** | 58 rows x 6 cols |
| `churn_model_results.csv` | **Exact Match** | 2 rows x 6 cols (ROC AUC 0.843 vs 0.763) |
| `cleaning_log.csv` | **Exact Match** | 12 rows x 3 cols |
| `cohort_retention.csv` | **Exact Match** | 166 rows x 5 cols |
| `coupon_redemption.csv` | **Exact Match** | 30 rows x 4 cols |
| `discount_by_category.csv` | **Exact Match** | 15 rows x 3 cols |
| `key_metrics.csv` | **Exact Match** | 15 rows x 2 cols |
| `kpi_overall.csv` | **Exact Match** | 1 row x 5 cols |
| `kpi_period.csv` | **Exact Match** | 24 rows x 6 cols |
| `recommendation_results.csv` | **Exact Match** | 2 rows x 2 cols (55.0% vs 52.5% hit rate@5) |
| `recommendation_rules.csv` | **Exact Match** | 18,632 rows x 6 cols |
| `segment_summary.csv` | **Minor Tie-Break Shift** | Champions: 770 (30.8% hh, 59.7% sales) in Drive vs 775 (31.0% hh, 60.2% sales) in local repro |
| `discount_by_segment.csv` | **Minor Tie-Break Shift** | Reflects the 5-household boundary shift in `segment_summary.csv` |
| `kpi_category.csv` | **Tie-Order Only** | Identical totals; tied zero-sales/small categories ordered differently |
| `kpi_store.csv` | **Tie-Order Only** | Identical totals; tied stores ordered differently |

## 3. Root Cause of Minor Shifts
In Step 7 (`rfm`), `SELECT household_key, ... FROM sales GROUP BY household_key` does not include an `ORDER BY` clause, so DuckDB returns households in parallel hash-aggregation order. When `pd.qcut(column.rank(method='first'), 4)` breaks ties on integer `recency_days` or `frequency` at quartile boundaries, a few households (~5 out of 2,500, or 0.2%) shift between adjacent RFM quartiles. All core KPIs, risk model metrics, campaign comparisons, and recommendation results are **100% identical**.
