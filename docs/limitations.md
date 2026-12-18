# Limitations & Honest Scope

1. **Public US Frequent-Shopper Panel:** Data comes from dunnhumby *The Complete Journey* (~2,500 frequent-shopper households in the US). It does not represent all store shoppers or real company data.
2. **Dataset Day Indices, Not Calendar Dates:** `DAY` and `WEEK_NO` are relative integer indices, so seasonal holidays and day-of-week calendar effects cannot be mapped directly to external events.
3. **Left-Censored History:** A household's first observed purchase in the dataset is not necessarily its first-ever purchase with the retailer.
4. **Partial Demographics:** `hh_demographic.csv` covers only a subset of households (~800 of 2,500), so demographics are excluded from core risk scoring to avoid biasing against unlabelled households.
5. **Unusual Quantity Records:** 23,136 transaction rows have `quantity > 100` (e.g., fuel or bulk items). All KPIs and models rely on `sales_value` and `basket_id` rather than `quantity`.
6. **No Randomised Experiment (No Causal Claims):** Historical campaign comparisons show that targeted households already spent more before campaigns began. Without a randomised control group, campaign spend differences cannot be claimed as causal lift.
7. **Definition of Churn Risk:** Here, "churn risk" strictly means **no recorded purchase in the next 30 days**, not permanent customer defection.
8. **AI & Email Execution Boundaries:** Gemini summaries and Gmail SMTP sending require owner-managed secrets in Google Colab. In this repository and CI, Gemini is skipped without a key and Gmail is verified in `DRY_RUN=True` mode only.
