# Business & Product Requirements Document (PRD)
## Grocery Retention Intelligence: Sales, Customer Risk and Product Analytics with AI-Assisted Insights

---

## 1. Document Control & Executive Summary

| Field | Value |
|---|---|
| **Document Title** | Grocery Retention Intelligence — Product & Business Requirements Document |
| **Version** | 1.0 (Deterministic Baseline) |
| **Author** | Saniya Saratkar |
| **Date** | 2026-12-18 |
| **Data Source** | dunnhumby *The Complete Journey* (public, anonymised US frequent-shopper panel) |
| **Status** | Portfolio & Pre-Pilot Specification (A/B test planned; email dry-run tested) |

### Executive Summary
Grocery retailers face silent customer attrition: unlike subscription businesses, shoppers do not cancel—they simply reduce trip frequency or stop visiting. Waiting 60+ days to react means the shopping habit is already broken. **Grocery Retention Intelligence** addresses three business questions on 2,500 frequent-shopper households (\$8,057,463.08 net sales across 275,907 baskets):
1. **Who is at risk of not buying in the next 30 days?** A leakage-free Logistic Regression model achieves **0.843 ROC AUC** and **47.4% precision in the top 10%** (**3.7x lift** over random contact), outperforming a simple recency rule (0.763 ROC AUC, 42.8% precision).
2. **What should we suggest to them?** Benchmarking on the final 90 days shows **Buy Again** (a household's own top 5 categories) achieves **79.5% precision@5** vs **75.8%** for Most Popular 5, while simple **Popularity** (**55.0%** hit rate@5) beats **Association Rules** (**52.5%**) for new-category discovery.
3. **How do we prove outreach works?** Historical campaign analysis reveals strong targeting bias across all 29 campaigns (targeted households already spent more before campaigns began), so no causal claim is made. Instead, a **50/50 controlled A/B test plan** (329 Treatment vs 345 Control households, 10.1 percentage-point smallest detectable difference) is specified.

---

## 2. Business Context: Premium Grocery & Omnichannel Retention
In premium grocery and quick-commerce, customer acquisition costs are high while basket margins are tight. Revenue is heavily concentrated: **Champions** (31.0% of households, 774 households) generate **60.2% of net sales** (\$4,849,627.20), and the top 20% of households generate **53.0% of sales**. Retaining high-value and slipping households (**High value, slipping**: 15.8% of households, 20.9% of sales) protects the core revenue base far more efficiently than broad, untargeted discounting (currently **15.2%** of pre-discount sales, or \$1,448,522.19).

---

## 3. Problem Statement, SMART Objectives & KPI Definitions

### Problem Statement
"Which active grocery households are likely to make no purchase in the next 30 days, which product categories should we suggest to them, and how would we prove that our retention action works?"

### SMART Objectives
- **Specific:** Rank active households (`<= 60` days since last purchase) by 30-day no-purchase probability, pair each with personalised staple or popular category suggestions, and separate 255 dormant households (60+ days inactive) into a dedicated win-back track.
- **Measurable:** Beat the simple recency baseline on ROC AUC (achieved **0.843 vs 0.763**) and top-10% precision (achieved **47.4% vs 42.8%**), and benchmark recommenders on 90-day holdout hit rate@5 and precision@5.
- **Achievable:** Run end-to-end inside a single, explainable Python + DuckDB + scikit-learn notebook with deterministic SQL ordering and automated CI checks.
- **Relevant:** Deliver executive-ready 3-page PNG/PDF dashboards, an Excel workbook, and a dry-run-verified weekly Gmail summary without exposing household-level identifiers.
- **Time-bound:** Evaluate risk over a strict 30-day forward window and design a 30-day controlled A/B pilot.

### KPI Definitions & Formulas

| KPI | Formula | Scope & Deterministic Value |
|---|---|---|
| **Total Sales** | `SUM(sales_value)` | Net sales after discounts: **\$8,057,463.08** |
| **Total Baskets** | `COUNT(DISTINCT basket_id)` | Unique shopping trips: **275,907** |
| **Average Basket Value** | `SUM(sales_value) / COUNT(DISTINCT basket_id)` | Net spend per basket: **\$29.20** |
| **Discount Rate (%)** | `100 * SUM(discount) / (SUM(sales_value) + SUM(discount))` | Pre-discount share: **15.2%** (\$1,448,522.19 total discount) |
| **30-Day No-Purchase Risk** | `1` if 0 purchases in `(snapshot_day, snapshot_day + 30]`, else `0` | Active households (`<= 60` days recency); **12.8%** test positive rate |
| **ROC AUC** | Area under ROC curve | Ranking quality (`0.5` random, `1.0` perfect): **0.843** vs **0.763** |
| **Top-10% Precision** | Positives in top 10% / count in top 10% | **47.4%** (model) vs **42.8%** (rule); **3.7x** lift over random |
| **Hit Rate@5** | Share of test households buying >= 1 of 5 new categories | **55.0%** (Popularity) vs **52.5%** (Association Rules) |
| **Precision@5** | Avg share of 5 suggested categories bought | **79.5%** (Buy Again) vs **75.8%** (Most Popular 5) |
| **Coupon Redemption (%)** | `100 * redeeming_households / targeted_households` | **12.3%** across household-campaign targets |

---

## 4. Stakeholders & Personas

| Persona | Core Questions | Key Deliverable Used |
|---|---|---|
| **Growth / CRM Manager** | Who is slipping in the next 30 days? Which group gets an offer vs a reminder? | Page 2 Dashboard, Action Summary, A/B Test Plan |
| **Category Manager** | Which categories drive core sales? Do association rules beat popularity? | Page 1 & Page 3 Dashboards, Category KPIs |
| **Operations / Store Lead** | Are store-level sales and basket sizes stable across 30-day periods? | `kpi_period.csv`, `kpi_store.csv`, Page 1 Dashboard |
| **Finance / Margin Lead** | How deep are discounts by segment (15.9%–17.4%) and category? | Page 3 Discount Chart, `discount_by_segment.csv` |
| **Executive Leadership** | What is the 1-page summary, what worked, and what is the next experiment? | Weekly Gmail Summary (`sample_email.png`), `dashboards.pdf` |

---

## 5. Scope, Out-of-Scope, Assumptions & Constraints

### In Scope
- Deterministic Python + DuckDB SQL notebook (`notebooks/grocery_analytics_final.ipynb`) running in both Google Colab and headless CI on synthetic sample data (`data/sample/`).
- 3-page corporate BI-style PNG dashboards (1920x1080, 150 DPI) + `dashboards.pdf` + `retention_report.xlsx`.
- Fact-checked Gemini executive summary (optional, skipped without key) and Gmail SMTP HTML report (`DRY_RUN=True` tested).

### Out of Scope
- Live CRM integration, automated Colab scheduling (free Colab requires manual weekly execution), causal uplift modelling, SKU-level margin optimisation, and enterprise BI/portal deployments (proposed in Section 15 Roadmap only).

### Assumptions & Constraints
- Privacy constraint: `household_key` is strictly excluded from all committed CSVs, dashboards, Gemini prompts, and emails.
- Attachment constraint: Combined email inline PNGs + `retention_report.xlsx` + `dashboards.pdf` must remain under **20 MB** (verified ~0.94 MB in dry run).

---

## 6. Business & Functional Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **BR-01** | Identify active households at risk of 30-day inactivity | High | Leakage-free snapshot model beats recency baseline on ROC AUC & top-10% precision |
| **BR-02** | Provide category suggestions excluding restricted items | High | Fuel, misc, alcohol, and tobacco excluded; Popularity vs Rules evaluated on last 90d |
| **BR-03** | Prevent causal misinterpretation of historical campaigns | High | All campaign comparisons explicitly labelled "comparison only, not proof of cause" |
| **BR-04** | Protect household privacy across all shared outputs | Critical | Automated assertions verify zero `household_key` in `data/output_aggregated/` |
| **FR-01** | Dual-mode execution (`IN_COLAB` vs local/CI) | High | Notebook runs headlessly on `data/sample/` via `nbconvert --execute` with exit code 0 |
| **FR-02** | Deterministic SQL & RFM outputs | High | Two consecutive full raw-data runs produce byte-identical aggregated CSVs |
| **FR-03** | Render 3-page 1920x1080 dashboard PNGs & PDF | High | All 3 PNGs pass visual inspection at 100% zoom and ~900px preview |
| **FR-04** | Dry-run-verified Gmail SMTP report builder | Medium | `DRY_RUN=True` validates subject, 3 inline `cid` PNGs, 2 attachments, and `< 20 MB` limit |
| **FR-05** | Numeric fact-checking on Gemini AI text | Medium | Every number > 5 in AI output not found in `facts` is flagged for manual review |

---

## 7. Data Sources, Data Dictionary & Cleaning Impact

### Raw Tables (dunnhumby *The Complete Journey*)
Seven CSV tables are ingested: `transaction_data` (line-item POS sales), `product` (department and commodity hierarchy), `hh_demographic` (partial household attributes), `campaign_desc` (campaign windows), `campaign_table` (targeted households), `coupon` (coupon-product-campaign links), and `coupon_redempt` (redemptions).

### Data Cleaning Log (`data/output_aggregated/cleaning_log.csv`)

| Table | Cleaning Action | Rows Affected | Rationale |
|---|---|---|---|
| `coupon` | Exact duplicate rows removed | **5,164** | Prevents double-counting eligible coupons |
| `product` | Empty `department` set to `UNKNOWN` | **15** | Eliminates null-group errors in SQL |
| `product` | Empty `commodity_desc` set to `UNKNOWN` | **15** | Standardises missing category labels |
| `transaction_data` | All-zero rows (qty, sales, 3 discounts = 0) removed | **9,419** | Removes void/non-monetary placeholder lines |
| `transaction_data` | `quantity > 100` (kept, flagged) | **23,136** | Preserves sales totals while avoiding quantity-based claims |
| `transaction_data` | Fuel or misc lines (kept, flagged) | **28,052** | Excluded from grocery category rankings and recommendations |

---

## 8. Methodology

![Figure 1: End-to-End Analytics Pipeline](docs/images/workflow_diagram.png)

### Exploratory Data Analysis (EDA)
Exploratory distributions of basket values, household spend, inter-visit gaps, and department shares are generated in Step 5 before modelling.

![Figure 2: EDA — Basket Value & Household Spend Distributions](docs/images/basket_value.png)

![Figure 3: EDA — Household Spend & Visit Gap Distributions](docs/images/visit_gaps.png)

### SQL Design & Deterministic RFM Segmentation
DuckDB executes all analytical queries against a unified `sales` view (`sql/01_sales_kpis.sql` through `sql/09_discount_analysis.sql`). To guarantee deterministic quartile tie-breaking in `pd.qcut(rank(method='first'), 4)`, the RFM query enforces `ORDER BY household_key`. Households are grouped into 5 segments: **Champions** (`r>=3, f>=3, m>=3`), **High value, slipping** (`r<=2, m>=3`), **Frequent** (`f>=3`), **Recent, low frequency** (`r>=3`), and **Low engagement**.

### Leakage-Free Risk Modelling & AI Controls
- **Point-in-time snapshots:** Features (`days_since_last`, `baskets_180d`, `baskets_30d`, `spend_180d`, `spend_30d`, `avg_basket_value`, `discount_share`) use strictly `day <= snapshot_day` over the prior 180 days for active households (`days_since_last <= 60`).
- **Time-based split:** 6 earlier monthly snapshots form the training set; 2 later snapshots (`max_day - 60`, `max_day - 30`) form the test set.
- **AI Guardrail:** Gemini (`gemini-3.5-flash-lite`) receives only aggregated summary tables, never `household_key`, and a regex check flags any ungrounded numbers.

---

## 9. Results: What Worked and What Did Not

### Sales & RFM Segments (`segment_summary.csv`, `discount_by_segment.csv`)

| Segment | Households | Household % | Avg Recency (Days) | Avg Baskets | Total Sales | Sales % | Discount % |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Champions** | 774 | 31.0% | 1.8 | 209.6 | \$4,849,627.20 | 60.2% | 15.8% |
| **High value, slipping** | 396 | 15.8% | 25.2 | 119.4 | \$1,680,362.30 | 20.9% | 16.2% |
| **Low engagement** | 770 | 30.8% | 64.4 | 32.8 | \$646,552.60 | 8.0% | 17.3% |
| **Recent, low frequency** | 356 | 14.2% | 2.3 | 46.7 | \$555,674.90 | 6.9% | 16.1% |
| **Frequent** | 204 | 8.2% | 11.0 | 120.0 | \$325,246.20 | 4.0% | 17.1% |

### Risk Model vs Recency Rule (`churn_model_results.csv`)

| Method | ROC AUC | Avg Precision | Precision in Top 10% | At-Risk Captured in Top 10% | Lift vs Random |
|---|---:|---:|---:|---:|---:|
| **Baseline rule (days since last)** | 0.763 | 0.343 | 42.8% | 33.3% | 3.337x |
| **Logistic regression** | **0.843** | **0.418** | **47.4%** | **37.0%** | **3.702x** |

### What Worked vs What Did NOT Work
- **Worked:** Logistic Regression outperformed the recency rule across every metric; **Buy Again** achieved **79.5% precision@5** vs **75.8%** for Most Popular 5.
- **Did NOT Work (Association Rules):** Association rules achieved **52.5% hit rate@5** vs **55.0%** for simple Popularity on new-category discovery.
- **Did NOT Work (Historical Campaign Attribution):** Across 29 analysed campaigns (with 12.3% coupon redemption across all 30 campaigns; Campaign 24 is outside the before/during window), targeted households spent more *before* campaigns began (~\$10.38/day vs ~\$4.40/day). Targeted spend changed more in 16 of 29 campaigns, which is **comparison only, not proof of cause**.

---

## 10. Dashboard Specification & Visual Outputs
Three 1920x1080 dashboard-style PNG reports (`dashboards.pdf` and `docs/images/`) are generated directly from aggregated tables. In addition, a complete **Power BI Desktop Build Kit** (`powerbi/`) provides Power Query M scripts, DAX measures, a JSON theme, `1280x720` page specs, and `validation_values.csv` so the same three pages can be rebuilt locally in Power BI Desktop (the `.pbix` file is built locally by the author and is not included yet).

![Figure 4: Dashboard Page 1 — Sales Overview](docs/images/dashboard_1_sales.png)

![Figure 5: Dashboard Page 2 — Customers & Marketing](docs/images/dashboard_2_customers_marketing.png)

![Figure 6: Dashboard Page 3 — Product Recommendations & A/B Plan](docs/images/dashboard_3_product.png)

---

## 11. Recommendations & Expected Impact (Hypotheses & Scenarios)

| Priority | Action | Target Group | Success Metric | Hypothesis / Scenario (Not a Proven Result) |
|---|---|---|---|---|
| **P1** | Protect Champions with priority service | 775 Champions | 30-day repeat rate & basket value | *Hypothesis:* Frictionless fulfilment retains 60.2% of sales without deeper discounts |
| **P1** | Launch 50/50 risk-ranked reminder pilot | 674 Medium/High-risk active | 30-day no-purchase rate (32.6% baseline) | *SCENARIO (assumption):* 10.1 pp MDE detectable in 1 cohort; 4.0 pp requires roughly 6 times the sample (about (10.1/4.0)^2; repeated cohorts would reuse the same households) |
| **P2** | Separate dormant win-back track | 255 Dormant (60+ days) | % returning within 30 days | *Hypothesis:* Dedicated win-back avoids subsidising active shoppers |
| **P2** | Deploy Popularity + Buy Again | All active shoppers | Hit rate@5 (55.0%) & Precision@5 (79.5%) | *Hypothesis:* Simpler rules deliver higher relevance than association rules (52.5%) |
| **P3** | Audit segment discount depth | Low engagement (17.3%) & Frequent (17.1%) | Margin-adjusted discount % | *Hypothesis:* Capping non-targeted discounts improves net contribution |

---

## 12. A/B Test Design (Plan Only — Not Yet Executed)
- **Groups:** 50/50 random split (fixed seed `42`) of Medium-risk (449) and High-risk (225) active households -> **329 Treatment** vs **345 Control** (`ab_test_plan.csv`).
- **Primary Metric:** 30-day no-purchase rate (actual historical Medium+High baseline: **32.6%** from `calibration_check.csv` / `ab_test_plan.csv`; lower is better).
- **Minimum Detectable Effect (MDE):** **10.1 percentage points** (`2.8 * sqrt(p * (1 - p) * (1/n1 + 1/n2))`, where the `2.8` factor approximates 5% two-sided significance and 80% statistical power).
- **Calibration Check:** The model is close to calibrated on the test period (12.7% predicted vs 12.8% actual; 4,495 rows from 2 snapshots, rows not independent), with a Brier score of **0.0893** (Low: 4.5% vs 4.3%; Medium: 24.8% vs 25.7%; High: 45.4% vs 46.4%).
- **Guardrails & Operational Discipline:** No early peeking before day 30; isolate test households from overlapping promotions; monitor discount cost and opt-out rates.

---

## 13. Solution Architecture & Automation
- **Interactive / Weekly Run:** Executed manually in Google Colab (`IN_COLAB=True`), reading from Drive and optionally calling Gemini (`GEMINI_API_KEY`) and Gmail SMTP (`GMAIL_ADDRESS`, `GMAIL_APP_PASSWORD`). Free Colab cannot be scheduled.
- **Gmail Dry-Run Verification:** Built and **dry-run tested** (`DRY_RUN=True`); validates subject, 3 inline `cid` PNGs, 2 attachments (`retention_report.xlsx`, `dashboards.pdf`), and `< 20 MB` total size.
- **CI/CD (GitHub Actions):** On every push, PR, manual dispatch, and weekly demo schedule, CI runs `notebooks/grocery_analytics_final.ipynb` headlessly on `data/sample/`, runs `pytest`, and uploads dashboards + Excel as artifacts.

![Figure 7: Weekly Gmail Report Preview (Dry-Run Verified with Placeholder Address)](docs/images/sample_email.png)

---

## 14. Risks, Limitations, Privacy & Responsible AI
- **Data Limitations:** Public US frequent-shopper panel (~2,500 households); integer `DAY`/`WEEK_NO` indices instead of calendar dates; left-censored purchase history; partial demographics; 23,136 high-quantity rows (`> 100`).
- **Privacy:** `household_key` is strictly excluded from `data/output_aggregated/`, dashboards, Gemini prompts, and email bodies.
- **Responsible AI:** Gemini receives only aggregated metrics, never PII or household IDs, and every generated number is checked against the input `facts` table.

---

## 15. Roadmap & Future Scope (Proposed Options Only)
- **Phase 2 (Real Company Data):** Calendar timestamps for seasonality, SKU-level gross margin, and store/delivery operational metrics (stockouts, late deliveries).
- **Phase 3 (Advanced & Enterprise):** Causal uplift modelling, automated CRM journeys, perishables demand forecasting, experimentation platform integration, and enterprise deployment of the locally built Power BI Desktop report (`powerbi/`) to **Power BI Service** and **SharePoint**.

---

## 16. Appendices

### Appendix A: Glossary
- **RFM:** Recency, Frequency, Monetary value segmentation.
- **Data Leakage:** Using future information (post-snapshot purchases) when building model features.
- **ROC AUC:** Area under the Receiver Operating Characteristic curve (ranking accuracy).
- **MDE:** Minimum Detectable Effect — smallest lift reliably detectable at 80% power.

### Appendix B: File Inventory
- Notebook: `notebooks/grocery_analytics_final.ipynb`
- SQL Queries: `sql/01_sales_kpis.sql` through `sql/09_discount_analysis.sql`
- Aggregated Outputs: 17 deterministic CSVs + `risk_summary.csv` in `data/output_aggregated/`
- Power BI Build Kit: `powerbi/` (`README.md`, `BUILD_GUIDE.md`, `powerquery/load_tables.m`, `model/data_model.md`, `dax/measures.dax`, `dax/calculated_columns.dax`, `theme/grocery_theme.json`, `pages/*.md`, `validation/validation_values.csv`, `validation/VALIDATION_CHECKLIST.md`; `.pbix` built locally by author, not included yet)
- Tests & CI: `tests/make_sample_data.py`, `tests/test_outputs.py`, `.github/workflows/ci.yml`

### Appendix C: Reproducibility Summary
All 17 aggregated CSVs in `data/output_aggregated/` were verified byte-identical across two consecutive full raw-data runs (`Run 1 == Run 2`) after adding deterministic `ORDER BY` clauses. See `docs/reproducibility.md` and `docs/number_audit.md`.
