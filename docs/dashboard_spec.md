# Dashboard Specification

This specification documents the 3-page dashboard-style report generated as 1920x1080 PNGs and a 3-page PDF (`outputs/dashboards/dashboards.pdf` and `docs/images/`), and pairs with the Power BI Desktop build kit in [powerbi/README.md](../powerbi/README.md) (DAX, Power Query, theme, and `1280x720` page specs; the `.pbix` file is built locally by the author and not included yet).

## Design Standards
- **Grid & Canvas:** 12-column grid, `#F4F6F5` canvas, `#FFFFFF` cards with `1px` `#D1D9D5` borders, zero gradients/shadows/emojis.
- **Palette:** Dark green (`#1B4332`, `#2D6A4F`) primary accent, amber (`#D97706`) warnings/highlights, neutral greys (`#4B5563`, `#9CA3AF`) context.
- **Privacy:** Zero `household_key` values anywhere.

## Page 1: Sales Overview (`dashboard_1_sales.png`)
| Element | Source Table | Fields & Format |
|---|---|---|
| KPI Card 1: Total Sales | `kpi_overall.csv` | `total_sales` (`$8.06M`) |
| KPI Card 2: Total Baskets | `kpi_overall.csv` | `baskets` (`275.9K`) |
| KPI Card 3: Avg Basket Value | `kpi_overall.csv` | `avg_basket_value` (`$29.20`) |
| KPI Card 4: Discount Rate | `key_metrics.csv`, `kpi_overall.csv` | `15.2%`, `total_discount` (`$1.45M`) |
| Line/Area Chart: Sales by 30-Day Period | `kpi_period.csv` | `period >= 5` vs `sales` (`$K`) |
| Horizontal Bar: Sales Share by Segment | `segment_summary.csv` | `segment` vs `sales_pct` (`%`) |
| Horizontal Bar: Top 10 Grocery Categories | `kpi_category.csv` | Filter out `KIOSK-GAS`, `MISC SALES TRAN`; `commodity_desc` vs `sales` (`$K`) |
| Takeaway Box | `segment_summary.csv`, `key_metrics.csv` | 3-bullet executive summary |

## Page 2: Customers & Marketing (`dashboard_2_customers_marketing.png`)
| Element | Source Table | Fields & Format |
|---|---|---|
| KPI Cards (4) | `risk_summary.csv`, `key_metrics.csv` | High-risk (`225`), Medium-risk (`449`), Dormant (`255`), Coupon Redemption (`12.3%`) |
| Grouped Bar: Households % vs Sales % | `segment_summary.csv` | `household_pct` vs `sales_pct` by `segment` |
| Grouped Bar: Risk Model vs Recency Rule | `churn_model_results.csv` | `roc_auc` and `precision_top_10pct` (`%`) |
| Heatmap: Cohort Retention | `cohort_retention.csv` | `cohort` (1-4) x `periods_later` (0-8), `retention_pct` |
| Grouped Bar: Campaign Before vs During | `campaign_results.csv` | Mean `avg_daily_spend_before` vs `avg_daily_spend_during` by `customer_group` |
| Action Summary Table | `risk_summary.csv`, `key_metrics.csv` | `risk_level`, `households`, `action` + Dormant row |

## Page 3: Product Recommendations & A/B Plan (`dashboard_3_product.png`)
| Element | Source Table | Fields & Format |
|---|---|---|
| Bar Chart: Recommendation Evaluation | `recommendation_results.csv`, `buy_again_results.csv` | `hit_rate_at_5` (`%`) & `precision_at_5_pct` (`%`) |
| Table: Top Bought-Together Pairs | `recommendation_rules.csv` | Top 7 rows: `item_a`, `item_b`, `confidence` (`%`), `lift` (`x`) |
| Horizontal Bar: Discount Rate by Segment | `discount_by_segment.csv` | `segment` vs `discount_pct` (`%`) |
| Card: Controlled A/B Test Plan | `ab_test_plan.csv` | Target, split (`329` vs `345`), baseline (`32.6%`), MDE (`10.1 pp`) |
| Card: Product Recommendations | `buy_again_results.csv`, `recommendation_results.csv` | 3-point product action summary |
