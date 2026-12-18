# Page 3 Specification: Product Recommendations & A/B Plan (`1280 x 720` px)

Header bar (`x=0, y=0, w=1280, h=54`, `#1B4332` fill, white text): **Grocery Retention Intelligence | Page 3: Product Recommendations & A/B Plan**
Footer (`x=32, y=698, w=1216, h=18`, `#4B5563`, 9pt): *Source: dunnhumby Complete Journey (public, anonymised). Frequent-shopper households only. Page 3/3*

| ID | Visual Type | Title | Fields / Measures | Filters & Sort | Data Labels & Format | Position `(x, y, w, h)` | Expected Value |
|---|---|---|---|---|---|---|---|
| `P3-C1` | Clustered Column Chart | Popularity beats rules on new categories (55.0% vs 52.5%) | Measures: `[Popularity Hit Rate]`, `[Rules Hit Rate]`, `[Most Popular Precision@5]`, `[Buy Again Precision@5]` | None | On (`0.0%`); `#2D6A4F`, `#9CA3AF`, `#9CA3AF`, `#1B4332` | `(32, 72, 595, 280)` | `55.0%`, `52.5%`, `75.8%`, `79.5%` |
| `P3-T1` | Table | Top Bought-Together Category Pairs (Lift & Confidence) | `recommendation_rules[item_a]`, `recommendation_rules[item_b]`, `recommendation_rules[confidence]`, `recommendation_rules[lift]` | Top N = 7 by `lift` desc | `confidence` (`0%`), `lift` (`0.0"x"`) | `(648, 72, 600, 280)` | Top: `SEAFOOD - MISC → SEAFOOD-FRESH` (`20.1x`) |
| `P3-C2` | Clustered Bar Chart | Discounts run 15.9% to 17.4% across segments | Y: `discount_by_segment[segment]`; X: `MAX(discount_by_segment[discount_pct])` | Sort by `discount_pct` desc | On (`0.0"%"`); `#D97706` for >= 17%, `#2D6A4F` others | `(32, 370, 486, 300)` | `15.9%` to `17.4%` |
| `P3-K1` | Multi-Row Card | Controlled A/B Test Plan | `[AB Treatment]`, `[AB Control]`, `[AB Baseline Rate]`, `[AB Smallest Detectable Difference]` | None | Target: Medium & High risk; `#,##0`, `0.0%`, `0.0 pp` | `(540, 370, 360, 300)` | `329` vs `345`; Baseline `32.6%`; MDE `10.1 pp` |
| `P3-T2` | Card / Text Box | Product Recommendations | `[Product Recommendation Text]` | None | `10pt` `#111827`, left-aligned | `(922, 370, 326, 300)` | Dynamic text (3 bullets) |
