# Grocery Retention Intelligence: Sales, Customer Risk and Product Analytics with AI-Assisted Insights

**Predicting 30-day grocery purchase risk, benchmarking product suggestions, and generating stakeholder-ready PNG/PDF & email reports from a single reproducible notebook.**

[![CI](https://github.com/Saniya1312S/grocery-retention-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/Saniya1312S/grocery-retention-intelligence/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-1B4332)
![SQL](https://img.shields.io/badge/SQL-DuckDB-2D6A4F)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**Tech Stack:** `SQL (DuckDB)` · `Python` · `pandas` · `NumPy` · `scikit-learn` · `matplotlib` · `openpyxl` · `Google Gemini` · `Gmail SMTP` · `pytest` · `GitHub Actions` · `Power BI (build kit: DAX and Power Query)`
*(Power BI Desktop build files are in [powerbi/README.md](powerbi/README.md); the `.pbix` file is built locally by the author and is not included yet.)*

---

## 1. The Project in 30 Seconds
- **Problem:** A grocery retailer needs to know which active households may not buy in the next 30 days, what to suggest to them, and how to prove any outreach actually works.
- **What I did:** Built an end-to-end Python + DuckDB SQL + scikit-learn pipeline on 2,500 frequent-shopper households (\$8.06M across 275,907 baskets), a Power BI Desktop build kit (`powerbi/`), fact-checked Gemini summaries, and a dry-run-verified Gmail report.
- **Main result:** A leakage-free risk model beats a simple recency rule (**0.843 vs 0.763 ROC AUC**; **47.4% vs 42.8%** precision in the riskiest 10%), while simple popularity (**55.0%** hit rate@5) beats association rules (**52.5%**) for new-category discovery.
- **What I would do next:** Run the designed 50/50 controlled A/B pilot (329 treatment vs 345 control Medium/High-risk households) to measure true causal lift before scaling offers.

---

## 2. The Business Problem
In premium grocery and quick-commerce, keeping an existing shopper is far cheaper than acquiring a new one. Unlike subscription businesses, grocery customers do not "cancel"—they simply stop coming back. If a team waits 60+ days to notice a missing shopper, the habit is already broken. By flagging households likely to go quiet in the **next 30 days** and pairing them with relevant staple suggestions, marketing can intervene early while protecting margins.

---

## 3. My Approach
The pipeline runs in six deterministic steps inside [notebooks/grocery_analytics_final.ipynb](notebooks/grocery_analytics_final.ipynb) (with extracted queries in [sql/](sql/)):

![End-to-End Analytics Pipeline](docs/images/workflow_diagram.png)

1. **Clean:** Remove exact duplicates (5,164 coupon rows) and all-zero lines (9,419 rows where quantity, sales, and all three discount fields are zero); keep and flag 4,980 zero-sales lines carrying discounts, 23,136 high-quantity lines (`> 100`), and 28,052 fuel/misc lines; standardise text.
2. **Explore:** Compute overall, 30-day period, category, and store KPIs in DuckDB SQL.
3. **Segment:** Score households on Recency, Frequency, and Monetary value (RFM quartiles 1-4) and track 30-day cohort retention.
4. **Predict Risk:** Build point-in-time 180-day snapshots for active households (`<= 60` days recency) and train Logistic Regression on earlier periods to predict no purchase in the next 30 days.
5. **Recommend:** Compare Association Rules, Popularity, and "Buy Again" (a household's own top 5 categories) on the final 90 days.
6. **Report:** Export aggregated CSVs, a multi-sheet Excel workbook (`retention_report.xlsx`), an optional Gemini summary, and a Gmail report, and feed the Power BI Desktop build kit (`powerbi/`).

---

## 4. The Dashboards

### Page 1: Sales Overview (`dashboard_1_sales.png`)
*Business question: Where do sales come from, and how concentrated is revenue?*
![Page 1 Sales Overview](docs/images/dashboard_1_sales.png)
- **KPIs at a glance:** \$8.06M net sales across 275.9K baskets, \$29.20 average basket value, and a 15.2% overall discount rate (\$1.45M).
- **Onboarding & stability:** Sales stabilise from 30-day period 5 onward (periods 1-4 reflect gradual household onboarding: `active_households` rises from 527 in period 1 to 2,142 in period 4).
- **Heavy concentration:** Champions (31.0% of households) generate 60.2% of total sales; Soft Drinks (\$328K) and Beef (\$312K) lead non-fuel categories.

### Page 2: Customers & Marketing (`dashboard_2_customers_marketing.png`)
*Business question: Who is at risk in the next 30 days, and did past campaigns prove lift?*
![Page 2 Customers and Marketing](docs/images/dashboard_2_customers_marketing.png)
- **Risk & dormancy split:** 225 High-risk and 449 Medium-risk active households are queued for a 50/50 test, while 255 dormant households (60+ days inactive) sit on a separate win-back list. Coupon redemption is 12.3% across 30 campaigns (Campaign 24 is excluded from before/during spend comparison).
- **Model vs rule:** Logistic Regression achieves 0.843 ROC AUC and 47.4% top-10% precision (3.7x lift over random), outperforming the recency rule (0.763 / 42.8%).
- **Campaign reality check:** Targeted households already spent more before campaigns started (comparison only, not proof of cause).

### Page 3: Product Recommendations & A/B Plan (`dashboard_3_product.png`)
*Business question: What should we suggest to shoppers, and how do we prove impact?*
![Page 3 Product Recommendations and A/B Plan](docs/images/dashboard_3_product.png)
- **Recommendation benchmark:** Popularity (55.0% hit rate@5) beats association rules (52.5%) for new categories; "Buy Again" (79.5% precision@5) beats Most Popular 5 (75.8%) for replenishment.
- **Discount depth:** Discounts range from 15.9% (Champions) to 17.4% (Low engagement).
- **Controlled A/B plan:** 329 Treatment vs 345 Control households (32.6% actual historical Medium+High baseline no-purchase rate; 10.1 percentage-point smallest detectable difference).

---

## 5. Key Findings

| Area | Finding | Evidence (from `data/output_aggregated/`) | Why It Matters |
|---|---|---|---|
| **Sales** | Revenue is highly concentrated in Champions | Champions are **31.0%** of households (774) and bring **60.2%** of sales (\$4.85M); top 20% bring **53.0%** | Losing even a small share of Champions has an outsized revenue impact |
| **Risk** | Past-behaviour model beats a simple recency rule | Logistic Regression: **0.843** ROC AUC, **47.4%** top-10% precision (**3.7x** lift) vs recency rule **0.763** / **42.8%** | Captures **37.0%** of all at-risk cases within the top 10% contact budget |
| **Product (Worked)** | "Buy Again" and Popularity win | Buy Again: **79.5%** precision@5 vs **75.8%** Popular 5; Popularity: **55.0%** new-category hit rate@5 | Simple, explainable rules outperform complex co-occurrence pairs |
| **Product (Did NOT Work)** | Association rules lost to popularity | Rules hit rate@5: **52.5%** vs Popularity **55.0%** | Complex rules add maintenance overhead without beating a popularity baseline |
| **Marketing (Did NOT Work)** | Historical campaigns show targeting bias, not causal lift | Targeted spend changed more in **16 of 29** campaigns; targeted households already spent more before campaigns | Cannot claim campaigns caused lift without a randomised control group |

---

## 6. Recommendations

All expected outcomes below are **hypotheses to test** (or labelled scenarios), never proven results.

| Action | Who | How to Measure | Success Metric | Expected Outcome (Hypothesis / Scenario) |
|---|---|---|---|---|
| **Protect Champions with friction-free service** | Champions (774 households, 60.2% of sales) | Track 30-day repeat rate and basket value | Retention % and avg basket value | *Hypothesis to test:* Priority slots and low-friction replenishment protect core revenue without extra discounting |
| **Run a 50/50 risk-ranked reminder pilot** | High (225) & Medium (449) risk households | 50/50 Treatment (329) vs Control (345), fixed seed | 30-day no-purchase rate (baseline **32.6%**) | *SCENARIO (assumption):* A 10.1+ percentage-point drop is detectable in one cohort; smaller effects (e.g., 4.0 pp) require roughly 6 times the sample (about (10.1/4.0)^2; repeated cohorts would reuse the same households). Model is close to calibrated on the test period (12.7% predicted vs 12.8% actual; 4,495 rows from 2 snapshots, rows not independent; Brier 0.0893) |
| **Separate dormant win-back track** | Dormant households (255, inactive 60+ days) | Track 30-day reactivation rate vs holdout | % placing >= 1 order | *Hypothesis to test:* Tailored win-back offers recover lapsed shoppers without inflating active-segment discounts |
| **Use Popularity + Buy Again now** | All active households | Online A/B click-through and conversion | Hit rate@5 (**55.0%**) & Precision@5 (**79.5%**) | *Hypothesis to test:* Replenishment reminders drive higher relevance than association rules (**52.5%**) |
| **Fix targeting before judging campaigns** | CRM / Growth team | Enforce random holdout groups on every campaign | Incremental net spend vs control | Eliminates selection bias observed across all 29 historical campaigns |
| **Review discount depth by segment** | Category & Finance teams | Margin-weighted discount audit | Discount % (currently **15.9%–17.4%**) | *Hypothesis to test:* Capping deep discounts on Low-engagement shoppers improves contribution margin |

---

## 7. AI-Powered Insights & Weekly Gmail Report
- **What Gemini sees:** Only aggregated summary tables (`kpi_overall`, `key_metrics`, `segment_summary`, and verified `findings`). Zero `household_key` values or raw transaction rows are ever sent.
- **Number-checking guardrail:** A regex audit extracts every number in Gemini's output and flags any figure not present in the input `facts` (`Numbers to check by hand`). In offline/CI runs without `GEMINI_API_KEY`, the cell skips cleanly.
- **Gmail report:** Built and **dry-run tested** (`DRY_RUN=True` validates subject, 3 inline `cid` PNGs, `retention_report.xlsx` + `dashboards.pdf` attachments, and the `< 20 MB` size limit). Real email sending runs manually from the owner's Google Colab session using Colab Secrets; it is never executed in CI.

![Gmail Report Preview](docs/images/sample_email.png)

---

## 8. How It Was Built

| Tool | Role in Project | Job-Description Mapping |
|---|---|---|
| **DuckDB & SQL** | Unified `sales` view, window functions (`RANK`, `LAG`), cohorts, market-basket pairs | Analytical SQL & data modelling |
| **Python (pandas, NumPy)** | Data profiling, cleaning log, feature engineering, A/B power calculation | Data wrangling & automation |
| **scikit-learn** | Scaled Logistic Regression, time-split validation, ROC AUC & lift | Propensity / churn modelling |
| **matplotlib** | Exploratory data analysis (EDA) distribution charts | Data exploration |
| **Power BI (Build Kit)** | Power Query M scripts, DAX measures, theme & page specs (`powerbi/`) | Executive dashboarding |
| **Google Gemini (`google-genai`)** | Aggregated executive summary with numeric fact-checking | Applied GenAI with guardrails |
| **Gmail SMTP (`smtplib`)** | HTML email builder with inline dashboards and `< 20 MB` attachment check | Automated stakeholder reporting |
| **pytest & GitHub Actions** | Headless notebook execution on synthetic data + automated assertions | CI/CD & analytics engineering |

---

## 9. How to Run It

### (a) In Google Colab (Full Dataset & Optional Live Gemini / Gmail)
1. Upload [notebooks/grocery_analytics_final.ipynb](notebooks/grocery_analytics_final.ipynb) to Google Colab.
2. Add the 3 secrets in Colab's Secrets panel and toggle **Notebook access ON** (only if you want live AI/email):
   | Secret Name | Purpose | Where to Get It |
   |---|---|---|
   | `GEMINI_API_KEY` | Generates the optional AI summary | Google AI Studio |
   | `GMAIL_ADDRESS` | Sender and recipient Gmail address | Your Google account |
   | `GMAIL_APP_PASSWORD` | 16-character SMTP app password | Google Account -> Security -> 2-Step Verification -> App passwords |
3. Click **Runtime -> Run all** and grant Google Drive access when prompted.

### (b) Locally or in CI (Synthetic Sample Data)
```bash
pip install -r requirements.txt
DATA_FOLDER=./data/sample OUTPUT_FOLDER=./outputs python -m nbconvert --to notebook --execute notebooks/grocery_analytics_final.ipynb --output /tmp/executed.ipynb
pytest -v
```

---

## 10. Repository Map
```text
grocery-retention-intelligence/
├── .github/workflows/ci.yml        # GitHub Actions CI on synthetic sample data
├── data/
│   ├── README.md                   # dunnhumby download & licensing instructions
│   ├── input/                      # Git-ignored raw data folder (.gitkeep only)
│   ├── output_aggregated/          # Verified deterministic aggregated CSVs (zero household_key)
│   ├── output_private/             # Git-ignored household-level outputs (.gitkeep only)
│   └── sample/                     # Small synthetic dataset with dunnhumby schema for CI
├── docs/                           # PRD (md/docx/pdf), number audit, interview guide, specs & images
├── notebooks/
│   └── grocery_analytics_final.ipynb  # Single source-of-truth notebook (outputs cleared)
├── powerbi/                        # Power BI Desktop build kit (DAX, Power Query, theme, page specs, validation)
├── sql/                            # 9 numbered, commented SQL files extracted from the notebook
├── tests/                          # Synthetic data generator & pytest validation suite
├── .env.example                    # Environment variable template (no secrets)
├── LICENSE                         # MIT License (code) + data terms note
└── requirements.txt                # Python dependencies
```

---

## 11. Automation and CI/CD
- **GitHub Actions (`ci.yml`):** Runs on every push, pull request, manual dispatch, and a weekly schedule labelled **"demo run on synthetic data"**. It executes the notebook headlessly on `data/sample/`, runs `pytest`, and uploads dashboards and `retention_report.xlsx` as workflow artifacts. Gemini and Gmail sending are skipped in CI (no secrets, `DRY_RUN=True`).
- **Owner Weekly Run (Manual):** Free Google Colab cannot be scheduled, so the owner runs the notebook manually each week in Colab to refresh Drive outputs and optionally send the Gmail report.

---

## 12. Limitations and Honesty
- Public US frequent-shopper panel (~2,500 households), not real company data.
- `DAY` and `WEEK_NO` are relative integer indices, not calendar dates.
- First observed purchase is not necessarily the household's first-ever purchase.
- Demographics are missing for many households and excluded from core risk scoring.
- Unusual quantity rows (`> 100`) exist, so KPIs and models rely on `sales_value` and `basket_id`.
- No randomised experiment has been run; historical campaign comparisons are not causal proof.
- AI-generated text is optional and every number is checked against calculated outputs; email sending is dry-run tested in CI and only runs live from the owner's Colab.

---

## 13. Power BI Build Kit
DAX, Power Query, theme and build steps are provided to rebuild these three pages in Power BI Desktop; the `.pbix` file is built locally by the author and is not included yet. See [powerbi/README.md](powerbi/README.md) and [powerbi/BUILD_GUIDE.md](powerbi/BUILD_GUIDE.md).

---

## 14. Future Scope
Proposed Phase 2 (calendar dates, SKU margins, delivery/store operations) and Phase 3 (uplift modelling, experimentation platform, enterprise service deployment) enhancements are documented in [docs/future_scope.md](docs/future_scope.md).

---

## 15. Interview Cheat Sheet
- **30-second pitch, 2-minute walkthrough, and 8 Q&As** (why 30 days, leakage prevention, why popularity won, why no causal claim, Gemini guardrails, Gmail dry-run, real-data upgrades, first A/B test) are in [docs/interview_guide.md](docs/interview_guide.md).
- Every cited figure is traced to its CSV and column in [docs/number_audit.md](docs/number_audit.md).

---

## 16. About Me
**Saniya Saratkar** — Aspiring Data Analyst focused on turning messy transactional data into explainable retention models, SQL pipelines, and decision-ready stakeholder reports.
GitHub: [https://github.com/Saniya1312S](https://github.com/Saniya1312S)
