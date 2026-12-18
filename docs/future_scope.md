# Future Scope

All items below are **proposed future enhancements** and are **not** implemented in the current project.

## Phase 2: Real Company Data & Richer Signals
- **Calendar Dates & Seasonality:** Replace relative integer `DAY` / `WEEK_NO` indices with actual timestamps to model payday cycles, weekend peaks, and holiday effects.
- **Product Margin & Cost Data:** Incorporate SKU-level gross margin and fulfilment costs so discount depth (currently 15.1% overall) is optimised for contribution margin rather than revenue alone.
- **Store & Delivery Operations:** Add stockout, delivery-slot, and fulfilment-delay signals to separate operational churn from price/assortment churn.

## Phase 3: Advanced Modelling, Experimentation & Enterprise Delivery
- **Controlled A/B Testing & Experimentation:** Run randomised 50/50 Treatment vs Control pilots on Medium/High-risk households (measuring 30-day return rate with margin and opt-out guardrails) to establish causal lift before scaling retention offers.
- **Uplift Modelling:** Move from propensity-to-churn modelling to causal uplift modelling (identifying "persuadable" households rather than "sure things" or "lost causes").
- **Automated CRM Journeys & Experimentation Platform:** Trigger real-time replenishment nudges and track multi-cohort A/B tests automatically.
- **Perishables Demand Forecasting:** Link retention cohorts with fresh/perishable inventory planning.
- **Enterprise BI Service & Delivery Options:** Publish the locally built Power BI Desktop report (`powerbi/GroceryRetention.pbix`, rebuilt from the `powerbi/` build kit) to a workspace in **Power BI Service** (requires a work/school account), and publish scheduled reports to **SharePoint** or internal cloud storage using enterprise workflow tools where company governance permits.
