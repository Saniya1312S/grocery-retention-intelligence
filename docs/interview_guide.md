# Interview Guide

## 1. 30-Second Pitch
"I built an end-to-end grocery retention analytics pipeline using Python, DuckDB SQL, and scikit-learn on 2,500 frequent-shopper households (\$8.06M across 275.9K baskets). I segmented customers with RFM—finding that Champions are 31.0% of households but drive 60.2% of sales—and built a leakage-free 30-day no-purchase risk model (0.843 ROC AUC, 3.7x lift over random). I also benchmarked product recommendations, built a Power BI Desktop kit (`powerbi/`), Gemini summaries, and a dry-run Gmail report with GitHub Actions CI."

## 2. 2-Minute Walkthrough
1. **Business Problem:** A grocery team wants to know who is likely to stop buying in the next 30 days, what to suggest to them, and how to prove outreach works.
2. **Data & Cleaning:** Using dunnhumby *The Complete Journey*, I audited and cleaned all 7 tables in Python, logging every change (5,164 duplicate coupon rows removed, 9,419 all-zero rows dropped, 4,980 zero-sales discount rows, 23,136 high-quantity rows, and 28,052 fuel/misc rows flagged).
3. **SQL & Segmentation:** In DuckDB, I built a unified `sales` view, period/category KPIs, 30-day cohort retention tables, and deterministic RFM segments (`ORDER BY household_key`).
4. **Risk Modelling (No Leakage):** Using 180-day rolling snapshots for active households (`<= 60` days recency) and a strict time-based train/test split, Logistic Regression achieved **0.843 ROC AUC** and **47.4% top-10% precision** vs **0.763** and **42.8%** for a simple recency rule.
5. **What Didn't Work:** Association rules (`52.5%` hit rate@5) lost to simple popularity (`55.0%`) for new-category discovery, and historical campaigns showed strong targeting bias (targeted households already spent ~\$10.38/day before campaigns vs ~\$4.40/day for non-targeted), proving we cannot claim causal lift without an A/B test.
6. **Action & Delivery:** I built a prioritised household action list (risk level, segment, usual and suggested categories, action), prepared a full Power BI Desktop build kit (`powerbi/`), added fact-checked Gemini summaries and a dry-run-verified Gmail SMTP cell, and wired GitHub Actions CI on synthetic sample data.

## 3. Eight Likely Interview Questions & Concise Answers

1. **Why predict "no purchase in the next 30 days" instead of permanent churn?**
   Grocery shopping is habitual and non-contractual—customers don't "cancel" a subscription. Defining risk as no purchase in the next 30 days (among households active in the last 60 days) gives marketing an actionable, measurable window to intervene before a household becomes dormant (60+ days inactive, 255 households here).

2. **How did you prevent data leakage in the risk model?**
   Every training and test row is built from a point-in-time `snapshot_day`. Features use strictly `day <= snapshot_day` (prior 180 days), the label uses strictly `(snapshot_day, snapshot_day + 30]`, and training snapshots (`train_days`) are strictly earlier than test snapshots (`max_day - 60`, `max_day - 30`).

3. **Why did simple popularity beat association rules on new categories?**
   Association rules (`52.5%` hit rate@5) require co-occurrence support thresholds and can overfit to niche pairs, whereas popular staples (`55.0%` hit rate@5) have broad household appeal. Meanwhile, for replenishment, "Buy Again" (a household's own top 5) reached **79.5% precision@5** vs **75.8%** for Most Popular 5.

4. **Why can't you claim the 29 historical campaigns increased sales?**
   Even in the 56 days *before* campaigns started, targeted households averaged ~\$10.38/day vs ~\$4.40/day for non-targeted households. Because targeting wasn't random, comparing before-and-during spend reflects selection bias, not causal proof.

5. **How do you prevent Gemini from hallucinating numbers?**
   Gemini only receives aggregated summary tables (never `household_key` or raw rows), is instructed not to calculate or invent numbers, and every numeric token in its output is programmatically diffed against the input `facts` string (`Numbers to check by hand`).

6. **How does the weekly Gmail report work without leaking secrets?**
   In Colab, the owner stores `GEMINI_API_KEY`, `GMAIL_ADDRESS`, and `GMAIL_APP_PASSWORD` in Colab Secrets (`userdata.get`). Outside Colab and in CI, `DRY_RUN=True` by default, so the email builder constructs and validates the MIME message (3 inline PNGs, 2 attachments, `< 20 MB` check) without connecting to SMTP.

7. **What would you change if you had real company data?**
   I would replace relative `DAY` indices with calendar dates (for day-of-week and holiday seasonality), join SKU-level gross margin (to optimise net profit rather than top-line sales), and add delivery/stockout operations data.

8. **What would you test first in production?**
   In a live environment (see `docs/future_scope.md`), I would run a controlled 50/50 experiment on Medium and High-risk households (using "Buy Again" reminders for regular categories and capped offers only for slipping high-value households) and measure the 30-day return rate against the control group.
