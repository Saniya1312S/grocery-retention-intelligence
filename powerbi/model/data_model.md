# Power BI Data Model Specification

## 1. Relationship Design: None Required (Single-Table-Per-Visual)
- **Relationships:** **NONE.** Every table in `data/output_aggregated/` is already pre-aggregated at its own analytical grain.
- **Why:** Linking `segment_summary`, `discount_by_segment`, and `risk_summary` on `segment` (or `campaign_results` and `coupon_redemption` on `campaign`) would introduce many-to-many or ambiguous cross-filtering without any analytical benefit. Keeping tables independent and placing all DAX measures in a dedicated `_Measures` table guarantees exact parity with the Python dashboards and zero accidental filter propagation.
- **Interactions:** In **Format → Edit interactions**, turn off cross-filtering between visuals where clicking a bar on one table shouldn't blank out another card.

## 2. Table Inventory, Grain & Column Types

| Table | Grain | Key / Dimension Columns | Numeric Columns |
|---|---|---|---|
| `_Measures` | Measure container | *(None — blank table created via Enter data)* | All DAX measures |
| `kpi_overall` | 1 row (overall) | — | `total_sales` (Decimal), `baskets` (Whole), `households` (Whole), `avg_basket_value` (Decimal), `total_discount` (Decimal) |
| `kpi_period` | 1 row per 30-day period | `period` (Whole) | `days_in_period` (Whole), `sales` (Decimal), `baskets` (Whole), `active_households` (Whole), `avg_basket_value` (Decimal) |
| `kpi_category` | 1 row per department + commodity | `department` (Text), `commodity_desc` (Text) | `sales` (Decimal), `baskets` (Whole), `discount` (Decimal) |
| `kpi_store` | 1 row per store | `store_id` (Whole) | `sales` (Decimal), `baskets` (Whole) |
| `segment_summary` | 1 row per RFM segment | `segment` (Text) | `households` (Whole), `avg_recency_days` (Decimal), `avg_baskets` (Decimal), `total_sales` (Decimal), `household_pct` (Decimal), `sales_pct` (Decimal) |
| `cohort_retention` | 1 row per cohort x period offset | `cohort` (Whole), `periods_later` (Whole) | `cohort_size` (Whole), `active` (Whole), `retention_pct` (Decimal) |
| `campaign_results` | 1 row per campaign x group | `campaign` (Whole), `description` (Text), `customer_group` (Text) | `households` (Whole), `avg_daily_spend_before` (Decimal), `avg_daily_spend_during` (Decimal) |
| `coupon_redemption` | 1 row per campaign (30 rows) | `campaign` (Whole) | `targeted_households` (Whole), `redeeming_households` (Whole), `redemption_rate_pct` (Decimal) |
| `churn_model_results` | 1 row per method (2 rows) | `method` (Text) | `roc_auc` (Decimal), `average_precision` (Decimal), `precision_top_10pct` (Decimal), `capture_top_10pct` (Decimal), `lift_vs_random` (Decimal) |
| `calibration_check` | 1 row per risk band + Overall | `risk_band` (Text) | `rows` (Whole), `mean_predicted_pct` (Decimal), `actual_no_purchase_pct` (Decimal), `brier_score` (Decimal) |
| `recommendation_results` | 1 row per method (2 rows) | `method` (Text) | `hit_rate_at_5` (Decimal) |
| `recommendation_rules` | 1 row per category pair | `item_a` (Text), `item_b` (Text) | `together` (Whole), `support` (Decimal), `confidence` (Decimal), `lift` (Decimal) |
| `buy_again_results` | 1 row per method (2 rows) | `method` (Text) | `precision_at_5_pct` (Decimal) |
| `discount_by_segment` | 1 row per RFM segment | `segment` (Text) | `discount_pct` (Decimal) |
| `ab_test_plan` | 1 row per plan item (6 rows) | `item` (Text), `value` (Text) | *(Numeric items parsed via `VALUE()` in DAX)* |
| `key_metrics` | 1 row per metric (15 rows) | `metric` (Text) | `value` (Decimal) |
| `risk_summary` | 1 row per risk_level x segment x action | `risk_level` (Text), `segment` (Text), `action` (Text) | `households` (Whole) |
