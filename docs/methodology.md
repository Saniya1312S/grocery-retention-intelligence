# Methodology

## 1. Data Cleaning & Quality Controls
- **Exact duplicates:** Dropped across all 7 tables (5,164 duplicate rows removed from `coupon`).
- **Text standardisation:** Trimmed leading/trailing whitespace on all text columns; empty `department` or `commodity_desc` mapped to `UNKNOWN` (15 product rows).
- **All-zero lines:** Dropped 9,419 transaction rows where `quantity == 0` AND `sales_value == 0` AND `retail_disc == 0` AND `coupon_disc == 0` AND `coupon_match_disc == 0`; kept and flagged 4,980 zero-sales rows carrying discounts.
- **Flagged edge cases (kept):** Flagged 23,136 rows with `quantity > 100` (so no conclusion relies on quantity) and 28,052 fuel/miscellaneous rows (`KIOSK-GAS`, `MISC SALES TRAN`), which are excluded from grocery category rankings and recommendations.

## 2. RFM Segmentation (Deterministic)
- Computed `recency_days` (`max_day - MAX(day)`), `frequency` (`COUNT(DISTINCT basket_id)`), and `monetary` (`SUM(sales_value)`) ordered by `household_key`.
- Assigned quartile scores `1..4` via `pd.qcut(rank(method='first'), 4)` and mapped to 5 interpretable segments: **Champions** (`r>=3, f>=3, m>=3`), **High value, slipping** (`r<=2, m>=3`), **Frequent** (`f>=3`), **Recent, low frequency** (`r>=3`), and **Low engagement**.

## 3. Leakage-Free 30-Day Risk Modelling
- **Snapshot design:** For each `snapshot_day`, features are computed strictly from `(snapshot_day - 180, snapshot_day]`: `days_since_last`, `baskets_180d`, `baskets_30d`, `spend_180d`, `spend_30d`, `avg_basket_value`, and `discount_share`.
- **Active filter:** Only households with `days_since_last <= 60` are included; households inactive 60+ days (255 households) are routed to a separate dormant win-back list.
- **Label:** `1` if the household has zero purchases in `(snapshot_day, snapshot_day + 30]`, else `0`.
- **Time-based split:** 6 earlier monthly snapshots for training, 2 later snapshots (`max_day - 60`, `max_day - 30`) for testing — zero future leakage.
- **Comparison:** Scaled Logistic Regression (`ROC AUC 0.843`, `top-10% precision 47.4%`) vs a simple recency rule (`ROC AUC 0.763`, `top-10% precision 42.8%`).

## 4. Campaign & Recommendation Evaluation
- **Campaigns:** Compared average daily spend 56 days before vs during 29 campaigns for `Targeted` vs `Not targeted` households. Targeted households already spent more before campaigns (`~$10.38` vs `~$4.40`), confirming targeting bias and no causal proof.
- **Recommendations:** Evaluated on the last 90 days (`cutoff = max_day - 90`), excluding fuel, misc, alcohol, and tobacco. Simple Popularity (`55.0%` hit rate@5) beat Association Rules (`52.5%` hit rate@5) for new-category discovery, while "Buy Again" (`79.5%` precision@5) beat Most Popular 5 (`75.8%`) for replenishment.
