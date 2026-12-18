# Future Scope

All items below are **proposed future enhancements** and are **not** implemented in the current project.

## Phase 2: Real Company Data & Richer Signals
- **Calendar Dates & Seasonality:** Replace relative integer `DAY` / `WEEK_NO` indices with actual timestamps to model payday cycles, weekend peaks, and holiday effects.
- **Product Margin & Cost Data:** Incorporate SKU-level gross margin and fulfilment costs so discount depth (currently 15.1% overall) is optimised for contribution margin rather than revenue alone.
- **Store & Delivery Operations:** Add stockout, delivery-slot, and fulfilment-delay signals to separate operational churn from price/assortment churn.

## Phase 3: Advanced Modelling & Enterprise Delivery
- **Uplift Modelling:** Move from propensity-to-churn modelling to causal uplift modelling (identifying "persuadable" households rather than "sure things" or "lost causes").
- **Automated CRM Journeys & Experimentation Platform:** Trigger real-time replenishment nudges and track multi-cohort A/B tests automatically.
- **Perishables Demand Forecasting:** Link retention cohorts with fresh/perishable inventory planning.
- **Enterprise BI & Delivery Options:** Rebuild the 3-page dashboard specification (`docs/dashboard_spec.md`) in an enterprise BI tool such as **Power BI**, and publish scheduled reports to **SharePoint** or internal cloud storage using enterprise workflow tools (e.g., Power Automate / Apps Script) where company governance permits.
