# Reproducibility Report

This document records the comparison between the earlier Colab outputs (`Drive OUTPUTS_FOLDER`) and the deterministic headless execution of [notebooks/grocery_analytics_final.ipynb](../notebooks/grocery_analytics_final.ipynb) against the read-only raw dunnhumby CSVs (`Drive RAW_DATA_FOLDER`).

## 1. Deterministic Source of Truth
To guarantee 100% reproducible outputs across Colab, local, and CI runs, deterministic `ORDER BY` clauses were added to:
- **Step 7 (`rfm`):** `ORDER BY household_key` (prevents quartile tie-breaking drift in `pd.qcut(rank(method='first'))`)
- **Step 6 (`kpi_category`):** `ORDER BY sales DESC, department, commodity_desc`
- **Step 6 (`kpi_store`):** `ORDER BY sales DESC, store_id`

Additionally, the Step 3 cleaning rule was refined after a discount audit: dropping rows only when `quantity == 0 AND sales_value == 0 AND retail_disc == 0 AND coupon_disc == 0 AND coupon_match_disc == 0` (9,419 all-zero rows), while keeping and flagging 4,980 zero-sales rows that carry discounts (`$10,330.35` in total discounts).

The full raw-data notebook was executed **twice** (`Run 1` and `Run 2`). All 19 aggregated CSV files were **byte-for-byte identical** between `Run 1` and `Run 2`. The deterministic rerun output was copied into `data/output_aggregated/` and is the **single source of truth** used across all dashboards, README, and PRD tables.

## 2. Independent Plain-Pandas Check & Basket Count Reconciliation (276,484 vs 275,907)
An independent plain-pandas script (no DuckDB) executed against raw `transaction_data.csv` confirmed exact agreement with `kpi_overall.csv` and `key_metrics.csv`:
- **Raw rows vs cleaned rows:** `2,595,732` raw rows -> `2,586,313` cleaned rows (**9,419** all-zero rows removed; **4,980** zero-sales rows with non-zero discounts kept and flagged).
- **Raw baskets vs cleaned baskets:** `276,484` distinct `basket_id`s in raw `transaction_data.csv` -> **275,907** distinct `basket_id`s after cleaning. The **577-basket difference** occurs because those 577 baskets consisted *exclusively* of all-zero lines (`quantity = 0`, `sales_value = 0`, and all three discount fields `= 0`) dropped during Step 3 cleaning.
- **Plain-pandas headline totals:** `total_sales = $8,057,463.08`, `households = 2,500`, `avg_basket_value = $29.20`, `total_discount = $1,448,522.19`, `discount_pct = 15.2%` — all matching `kpi_overall.csv` and `key_metrics.csv` exactly.
