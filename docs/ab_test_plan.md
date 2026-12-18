# Controlled A/B Test Plan

Because historical campaign data shows strong targeting bias (targeted households already spent more before campaigns started), only a randomised controlled experiment can prove whether retention outreach works. **No experiment has been run yet.**

## 1. Experiment Specification (from `data/output_aggregated/ab_test_plan.csv`)
- **Hypothesis:** Sending personalised replenishment reminders (and capped offers for slipping high-value households) reduces the 30-day no-purchase rate among Medium and High-risk households compared with no extra contact.
- **Target Population:** Active households (purchased within 60 days) ranked in the top 30% of predicted 30-day no-purchase risk (`High` = 225, `Medium` = 449; total = **674** households).
- **Randomisation (fixed seed `42`, 50/50 split):**
  - **Treatment:** **329** households (receive outreach)
  - **Control:** **345** households (receive no extra contact)
- **Primary Success Metric:** 30-day no-purchase rate (`%` of households with 0 purchases in the next 30 days; lower is better).
- **Baseline Rate (Control expectation):** **31.9%**
- **Smallest Detectable Difference (MDE, 80% power, alpha=0.05):** **10.1 percentage points** (i.e., Treatment would need to drop below ~21.8% to be reliably detected in a single 674-household cohort).

## 2. Guardrails & Decision Rules
- **Guardrail metrics:** Average discount depth (`%`), net margin per basket, and opt-out/unsubscribe rate.
- **Do not peek:** Evaluate only after the full 30-day observation window closes.
- **Avoid overlapping campaigns:** Exclude test households from concurrent ad-hoc promotions during the 30-day window.
- **Decision rule:** Ship if Treatment reduces the 30-day no-purchase rate with `p < 0.05` AND discount cost stays within margin guardrails; otherwise iterate on creative/offer depth or pool multiple monthly cohorts for higher statistical power.

## 3. Power & Simulation Note (Demonstration Only)
The notebook includes `ab_sample_size()` and a fixed-seed (`seed=42`) binomial **SIMULATION (demonstration only, not a result)** illustrating an assumed 4.0 percentage-point reduction. To detect a smaller 4.0 pp effect at 80% power (`p=0.319`), ~1,860 households per group would be required — achievable by pooling 5-6 monthly cohorts.
