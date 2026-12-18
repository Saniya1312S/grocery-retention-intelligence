# Data Dictionary

Source dataset: **dunnhumby — *The Complete Journey*** (anonymised US frequent-shopper household panel). All column names are normalised to lowercase and stripped of whitespace during ingestion.

## 1. Raw Input Tables (7 Core Tables Loaded by the Notebook)

| Table | Key Columns | Description |
|---|---|---|
| `transaction_data` | `household_key`, `basket_id`, `day`, `product_id`, `quantity`, `sales_value`, `store_id`, `retail_disc`, `trans_time`, `week_no`, `coupon_disc`, `coupon_match_disc` | Line-item POS transactions across 2,500 households. `day` and `week_no` are relative dataset indices, not calendar dates. Discount columns are negative or zero. |
| `product` | `product_id`, `manufacturer`, `department`, `brand`, `commodity_desc`, `sub_commodity_desc`, `curr_size_of_product` | Product hierarchy lookup. Empty `department` or `commodity_desc` values are standardised to `UNKNOWN`. |
| `hh_demographic` | `household_key`, `classification_1`..`5`, `homeowner_desc`, `kid_category_desc` | Partial household demographic attributes (available for a subset of households; not required for core modelling). |
| `campaign_desc` | `description`, `campaign`, `start_day`, `end_day` | Campaign metadata including type (`TypeA`, `TypeB`, `TypeC`) and active day window. |
| `campaign_table` | `description`, `household_key`, `campaign` | Maps which households were targeted by each campaign. |
| `coupon` | `coupon_upc`, `product_id`, `campaign` | Links coupon UPCs to eligible products and campaigns. |
| `coupon_redempt` | `household_key`, `day`, `coupon_upc`, `campaign` | Records actual coupon redemptions by household, day, and campaign. |

## 2. Aggregated Output Tables (`data/output_aggregated/`)
All tables in `data/output_aggregated/` are aggregated and contain **zero** `household_key` columns:
- `kpi_overall.csv`, `kpi_period.csv`, `kpi_category.csv`, `kpi_store.csv` — Sales, basket, and discount summaries.
- `segment_summary.csv` — RFM segment counts, average recency/baskets, and share of households vs sales.
- `cohort_retention.csv` — Retention percentage by first-seen 30-day cohort and periods elapsed.
- `churn_model_results.csv` — Logistic regression vs recency baseline evaluation metrics.
- `campaign_results.csv`, `coupon_redemption.csv` — 56-day before vs during campaign spend and coupon redemption rates.
- `recommendation_results.csv`, `recommendation_rules.csv`, `buy_again_results.csv` — Category recommendation evaluation and association rules.
- `discount_by_segment.csv`, `discount_by_category.csv` — Discount depth percentages.
- `risk_summary.csv`, `cleaning_log.csv`, `key_metrics.csv`, `calibration_check.csv` — Action counts, cleaning audit, KPI summary, and model calibration.
