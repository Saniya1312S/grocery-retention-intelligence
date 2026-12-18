# Controlled A/B Test Plan

Because historical campaign data shows strong targeting bias (targeted households already spent more before campaigns started), only a randomised controlled experiment can prove whether retention outreach works. **No experiment has been run yet.**

## 1. Experiment Specification (from `data/output_aggregated/ab_test_plan.csv`)
- **Hypothesis:** Sending personalised replenishment reminders (and capped offers for slipping high-value households) reduces the 30-day no-purchase rate among Medium and High-risk households compared with no extra contact.
- **Target Population:** Active households (purchased within 60 days) ranked in the top 30% of predicted 30-day no-purchase risk (`High` = 225, `Medium` = 449; total = **674** households).
- **Randomisation (fixed seed `42`, 50/50 split):**
  - **Treatment:** **329** households (receive outreach)
  - **Control:** **345** households (receive no extra contact)
- **Primary Success Metric:** 30-day no-purchase rate (`%` of households with 0 purchases in the next 30 days; lower is better).
- **Baseline Rate (Actual Historical Medium+High Rate):** **32.6%** (computed from known outcomes in historical test snapshots using the same 70/20/10 rank bands, not from mean predicted probabilities).
- **Smallest Detectable Difference (MDE, 80% power, alpha=0.05):** **10.1 percentage points** (`2.8 * sqrt(p * (1 - p) * (1/n1 + 1/n2))`, where `2.8` approximates `z_0.975 + z_0.80 = 1.96 + 0.84` for 5% two-sided significance and 80% statistical power).

## 2. Model Calibration Check (`data/output_aggregated/calibration_check.csv`)

| Risk Band | Test Rows | Mean Predicted (%) | Actual No-Purchase (%) | Brier Score |
|---|---:|---:|---:|---:|
| **Low (bottom 70%)** | 3,147 | 4.5% | 4.3% | 0.0893 |
| **Medium (70%–90%)** | 898 | 24.8% | 25.7% | 0.0893 |
| **High (top 10%)** | 450 | 45.4% | 46.4% | 0.0893 |
| **Overall** | **4,495** | **12.7%** | **12.8%** | **0.0893** |

The logistic model is **close to calibrated on the test period** (12.7% predicted vs 12.8% actual; 4,495 rows from 2 snapshots, rows not independent; Brier score **0.0893**).

## 3. Guardrails & Decision Rules
- **Guardrail metrics:** Average discount depth (`%`), net margin per basket, and opt-out/unsubscribe rate.
- **Do not peek:** Evaluate only after the full 30-day observation window closes.
- **Avoid overlapping campaigns:** Exclude test households from concurrent ad-hoc promotions during the 30-day window.
- **Decision rule:** Ship if Treatment reduces the 30-day no-purchase rate with `p < 0.05` AND discount cost stays within margin guardrails; otherwise iterate on creative/offer depth or pool multiple monthly cohorts for higher statistical power.

## 4. Power & Simulation Note (Demonstration Only)
The notebook includes `ab_sample_size()` and a fixed-seed (`seed=42`) binomial **SIMULATION (demonstration only, not a result)** illustrating an assumed 4.0 percentage-point reduction. To detect a smaller 4.0 pp effect at 80% power (`p=0.326`), ~1,877 households per group would be required — roughly 6 times the sample (about (10.1/4.0)^2; repeated cohorts would reuse the same households).
