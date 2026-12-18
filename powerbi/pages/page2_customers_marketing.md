# Page 2 Specification: Customers & Marketing (`1280 x 720` px)

Header bar (`x=0, y=0, w=1280, h=54`, `#1B4332` fill, white text): **Grocery Retention Intelligence | Page 2: Customers & Marketing**
Footer (`x=32, y=698, w=1216, h=18`, `#4B5563`, 9pt): *Source: dunnhumby Complete Journey (public, anonymised). Frequent-shopper households only. Page 2/3*

| ID | Visual Type | Title | Fields / Measures | Filters & Sort | Data Labels & Format | Position `(x, y, w, h)` | Expected Value |
|---|---|---|---|---|---|---|---|
| `P2-K1` | Card | HIGH-RISK HOUSEHOLDS | `[High Risk Households]` | None | `24pt` `#D97706`, `#,##0` | `(32, 72, 288, 96)` | `225` |
| `P2-K2` | Card | MEDIUM-RISK HOUSEHOLDS | `[Medium Risk Households]` | None | `24pt` `#D97706`, `#,##0` | `(340, 72, 288, 96)` | `449` |
| `P2-K3` | Card | DORMANT (60+ DAYS) | `[Dormant Households]` | None | `24pt` `#1B4332`, `#,##0` | `(648, 72, 288, 96)` | `255` |
| `P2-K4` | Card | COUPON REDEMPTION | `[Coupon Redemption Rate]` | None | `24pt` `#1B4332`, `0.0%` (subtitle: `Across 30 campaigns`) | `(956, 72, 292, 96)` | `12.3%` (`30` campaigns) |
| `P2-C1` | Clustered Bar Chart | Champions: 31% households vs 60% sales | Y: `segment_summary[segment]`; X: `[Segment Household %]`, `[Segment Sales %]` | Sort by `[Segment Sales %]` desc | `#9CA3AF` Households %, `#1B4332` Sales % | `(32, 184, 396, 224)` | Champions `31.0%` vs `60.2%` |
| `P2-C2` | Clustered Column Chart (or 2 side-by-side cards/columns) | Risk model beats recency rule (3.7x lift) | X: `churn_model_results[method]`; Y: `[Model ROC AUC]` / `[Rule ROC AUC]` (`0.000`) & `[Model Top 10 Precision]` / `[Rule Top 10 Precision]` (`0.0%`) | Sort: Rule left, Model right | Show ROC AUC as **`0.843` vs `0.763`** (3 decimals, NOT %); Precision as **`47.4%` vs `42.8%`** | `(448, 184, 396, 224)` | `0.843` vs `0.763`; `47.4%` vs `42.8%` |
| `P2-C3` | Matrix (Heatmap) | Cohort retention (frequent-shopper panel; cohorts 1-4) | Rows: `cohort_retention[cohort]`; Cols: `cohort_retention[periods_later]`; Values: `[Retention %]` | Filter: `cohort <= 4` AND `periods_later <= 8` | Background conditional formatting (`#D8F3DC` to `#1B4332`), `0` decimals | `(864, 184, 384, 224)` | Cohort 1–4, 77%–100% |
| `P2-C4` | Clustered Column Chart | Targeted households already spent more before campaigns | X: `campaign_results[customer_group]`; Y: `[Avg Daily Spend Before]`, `[Avg Daily Spend During]` | Sort: Targeted, Not targeted | On (`$#,##0.00`); `#9CA3AF` Before, `#D97706` During; footnote: *Comparison only, not proof of cause (16/29 higher). Campaign 24 excluded.* | `(32, 424, 595, 256)` | Targeted `\$10.38`→`\$10.48` vs `\$4.40`→`\$4.52` |
| `P2-T1` | Table | Action Plan by Risk Level (50/50 Treatment/Control) | `risk_summary[risk_level]`, `risk_summary[action]`, `SUM(risk_summary[households])` | Sort: High, Medium, Low | Header `#1B4332` white text; add Dormant (`255`) note | `(648, 424, 600, 256)` | High `225`, Med `449`, Low `1,571` |
