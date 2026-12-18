# Page 1 Specification: Sales Overview (`1280 x 720` px)

Header bar (`x=0, y=0, w=1280, h=54`, `#1B4332` fill, white text): **Grocery Retention Intelligence | Page 1: Sales Overview** (`DEMO PROJECT` badge on right).
Footer (`x=32, y=698, w=1216, h=18`, `#4B5563`, 9pt): *Source: dunnhumby Complete Journey (public, anonymised). Frequent-shopper households only. Page 1/3*

| ID | Visual Type | Title | Fields / Measures | Filters & Sort | Data Labels & Format | Position `(x, y, w, h)` | Expected Value |
|---|---|---|---|---|---|---|---|
| `P1-K1` | Card | TOTAL SALES | `[Total Sales]` | None | `24pt` `#1B4332`, `$#,##0.00` (or `$0.00M`) | `(32, 72, 288, 96)` | `\$8,057,463.08` (`\$8.06M`) |
| `P1-K2` | Card | TOTAL BASKETS | `[Baskets]` | None | `24pt` `#1B4332`, `#,##0` | `(340, 72, 288, 96)` | `275,907` (`275.9K`) |
| `P1-K3` | Card | AVG BASKET VALUE | `[Avg Basket Value]` | None | `24pt` `#1B4332`, `$#,##0.00` | `(648, 72, 288, 96)` | `\$29.20` |
| `P1-K4` | Card | DISCOUNT RATE | `[Discount Rate]` | None | `24pt` `#D97706` (amber), `0.0%` | `(956, 72, 292, 96)` | `15.2%` |
| `P1-C1` | Line / Area Chart | Sales stabilise across complete 30-day periods (periods 5+) | X: `kpi_period[period]`; Y: `[Sales (complete periods)]` | Filter: `period >= 5` AND `days_in_period = 30` (or `Include in Sales Trend = "Yes"`); X-axis categorical/integer | `#1B4332` line + light green shade; Y in `$K` | `(32, 184, 716, 224)` | Periods 5–23 (`19` complete periods) |
| `P1-C2` | Clustered Bar Chart | Champions bring 60.2% of total sales | Y: `segment_summary[segment]`; X: `[Segment Sales %]` | Sort by `[Segment Sales %]` desc | On (`0.0%`); `#1B4332` Champions, `#D97706` Slipping, `#9CA3AF` others | `(768, 184, 480, 224)` | Champions `60.2%` |
| `P1-C3` | Clustered Bar Chart | Top 10 grocery categories (fuel and misc excluded) | Y: `kpi_category[commodity_desc]`; X: `[Category Sales]` | Visual filter: `department` NOT IN `{"KIOSK-GAS", "MISC SALES TRAN"}`; Top N = 10 by `[Category Sales]` | On (`$#,##0`); `#2D6A4F` | `(32, 424, 716, 256)` | Top: `SOFT DRINKS` (`\$328K`) |
| `P1-T1` | Card / Text Box | Key Takeaways: Sales | `[Top Category Takeaway Text]` | None | `10pt` `#111827`, left-aligned | `(768, 424, 480, 256)` | Dynamic text (3 bullets) |
