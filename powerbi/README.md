# Power BI Build Kit (`powerbi/`)

This folder contains everything needed to rebuild the three **Grocery Retention Intelligence** report pages in **Power BI Desktop** (free, Windows) from the aggregated, non-identifying CSVs in `data/output_aggregated/`.

> **Honest Status:** DAX written and logic-checked; **not executed in Power BI Desktop**; `.pbix` not included.

> **Placeholder Path & Mixed-Type Note:** `FolderPath` in `powerquery/load_tables.m` uses a generic placeholder (`C:\path\to\...`), never a personal path. Mixed-type columns such as `ab_test_plan[value]` intentionally load as `Text.Type` in Power Query and are parsed with `VALUE(SELECTEDVALUE(...))` in DAX.

## Artifact Status

| Component | Status | File |
|---|---|---|
| Power Query M Scripts | Written (17 tables + `FolderPath` parameter) | [powerquery/load_tables.m](powerquery/load_tables.m) |
| Data Model Spec | Written (star-free single-table-per-visual design) | [model/data_model.md](model/data_model.md) |
| DAX Measures | Written & syntax/column-checked (not run in Power BI) | [dax/measures.dax](dax/measures.dax) |
| Calculated Columns | Written (1 optional trend filter column) | [dax/calculated_columns.dax](dax/calculated_columns.dax) |
| Power BI Theme | Written & JSON-validated (`Segoe UI`, green/amber/grey) | [theme/grocery_theme.json](theme/grocery_theme.json) |
| Page Specifications | Written (1280x720 coordinates for Pages 1–3) | [pages/](pages/) |
| Validation Values | Computed from `data/output_aggregated/` | [validation/validation_values.csv](validation/validation_values.csv) |
| `.pbix` Report File | **NOT included yet** (owner builds locally) | — |

## 10-Line Quick Start
1. Install **Power BI Desktop** (free, Windows).
2. Clone this repository and note the full local path to `data/output_aggregated`.
3. Open Power BI Desktop → **Home → Transform data** → create a Text parameter named `FolderPath` pointing to that folder.
4. Open **Advanced Editor** for each query in `powerquery/load_tables.m` and click **Close & Apply**.
5. Create a blank `_Measures` table (**Home → Enter data**), then paste the measures from `dax/measures.dax`.
6. Import `theme/grocery_theme.json` via **View → Themes → Browse for themes**.
7. Build Pages 1–3 (`1280 x 720`) using `pages/page1_sales.md`, `pages/page2_customers_marketing.md`, and `pages/page3_product.md`.
8. Verify every card and chart against `validation/validation_values.csv` using `validation/VALIDATION_CHECKLIST.md`.
9. Save locally as `powerbi/GroceryRetention.pbix` and export PDF / screenshots to `powerbi/screenshots/`.
10. Follow [BUILD_GUIDE.md](BUILD_GUIDE.md) for detailed click-by-click instructions.
