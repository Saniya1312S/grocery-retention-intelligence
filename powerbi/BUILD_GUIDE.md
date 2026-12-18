# Power BI Build Guide (Step-by-Step)

Follow these steps to rebuild the three **Grocery Retention Intelligence** pages in **Power BI Desktop** from `data/output_aggregated/`.

> **Note:** Power BI Desktop is Windows-only and free. If you are on macOS or Linux, you will need a Windows PC or Windows VM.

---

## Schedule Options
- **90-Minute Express Build:** Load CSVs + `_Measures` + Theme + Page 1 & Page 2 KPIs/charts + Validation.
- **Half-Day Complete Build (~3–4 hours):** All 17 tables, full 3-page pixel-aligned layout, interaction tuning, full validation against `validation_values.csv`, PDF export, and screenshots.

---

## Step-by-Step Instructions

### Step 1: Install Power BI Desktop
1. Download and install **Microsoft Power BI Desktop** (free from Microsoft Store or `powerbi.microsoft.com/desktop`).
2. Open Power BI Desktop and close the startup splash screen.

### Step 2: Get the Repository Data
1. Clone or download the `grocery-retention-intelligence` repository locally.
2. Copy the full path to the `data\output_aggregated` folder (e.g., `C:\Users\<YourName>\...\grocery-retention-intelligence\data\output_aggregated`).

### Step 3: Load Tables in Power Query
1. On the **Home** ribbon, click **Transform data** to open Power Query Editor.
2. Click **Manage Parameters → New Parameter**:
   - **Name:** `FolderPath`
   - **Type:** `Text`
   - **Current Value:** paste your local `data\output_aggregated` path.
3. For each of the 17 queries in [powerquery/load_tables.m](powerquery/load_tables.m):
   - Click **New Source → Blank Query**.
   - Rename the query in the right **Properties** pane (e.g., `kpi_overall`).
   - Click **Home → Advanced Editor**, paste that table's `let ... in` block, and click **Done**.
   - Confirm column types (`Decimal Number`, `Whole Number`, `Text`) match the script.
4. Click **Home → Close & Apply**.

### Step 4: Verify Model View (No Relationships)
1. Click the **Model** icon on the left sidebar.
2. Confirm **zero** relationships exist between tables (delete any auto-detected relationships if Power BI created them). See [model/data_model.md](model/data_model.md) for why each visual draws from a single table.

### Step 5: Create `_Measures` and Paste DAX
1. On the **Home** ribbon, click **Enter data**. Leave the table empty, name it `_Measures`, and click **Load**.
2. In the **Data** pane, right-click `_Measures` → **New measure** for each measure in [dax/measures.dax](dax/measures.dax).
3. Paste the DAX, assign the **Display folder** (`0 Helpers`, `1 Sales`, `2 Customers and Marketing`, `3 Product`), and set the format shown in the measure's `// Format:` comment (`$#,##0.00`, `0.0%`, `#,##0`, `0.000` for ROC AUC).
4. Optional: in **Data** view, select `kpi_period` → **New column** and paste `Include in Sales Trend` from [dax/calculated_columns.dax](dax/calculated_columns.dax).
5. Right-click `Column1` inside `_Measures` → **Hide** (so `_Measures` becomes a clean measure-only icon).

### Step 6: Configure Canvas & Import Theme
1. Click an empty spot on Page 1 → **Format your report page → Canvas settings → Type: 16:9** (`1280 x 720` px).
2. Go to **View → Themes → Browse for themes** and select [theme/grocery_theme.json](theme/grocery_theme.json).
3. Confirm the canvas background turns `#F4F6F5` and the default font is **Segoe UI**.

### Step 7: Build Pages 1, 2, and 3
1. Follow [pages/page1_sales.md](pages/page1_sales.md), [pages/page2_customers_marketing.md](pages/page2_customers_marketing.md), and [pages/page3_product.md](pages/page3_product.md) for exact positions (`x, y, width, height`), filters, and sorting.
2. Turn off visual gridlines and unnecessary axis titles where data labels are shown.
3. Use **Format → Align** and **Distribute** to align card edges; use **Home → Format Painter** to copy card borders (`#D1D9D5`, 1px).
4. Enable **View → Lock objects** when layout is final, and add **Alt text** (`Format → General → Alt text`) on each visual.

### Step 8: Configure Visual Interactions
1. Select a visual, go to **Format → Edit interactions**, and click the **None** icon (circle with slash) on unrelated cards/charts so clicking a bar does not blank out independent KPIs.

### Step 9: Validate Numbers
1. Compare every card, bar, and table cell against [validation/validation_values.csv](validation/validation_values.csv) using [validation/VALIDATION_CHECKLIST.md](validation/VALIDATION_CHECKLIST.md).

### Step 10: Export & Save Locally
1. Save locally as `powerbi/GroceryRetention.pbix` (**File → Save**).
2. Export a static copy via **File → Export → Export to PDF** and capture screenshots into `powerbi/screenshots/`.

### Step 11: Optional Template & Service Note
- **Optional Template:** **File → Export → Power BI template (.pbit)** saves the model/layout without data so anyone can enter their own `FolderPath`.
- **Power BI Service:** Publishing to `app.powerbi.com` requires a work or school Microsoft 365 account and is **NOT required** for this portfolio project.

---

## Troubleshooting

| Issue | Likely Cause | Fix |
|---|---|---|
| `FolderPath` error on refresh | Missing trailing backslash or wrong path | Check `Manage Parameters → FolderPath` has no trailing `\` (the query appends `\file.csv`) |
| Decimal/comma parse errors | Non-US regional locale | In Power Query, use **Using Locale → English (United States)** on `Number.Type` columns |
| Blank KPI card | Filter mismatch or wrong measure string | Verify exact `key_metrics[metric]` / `ab_test_plan[item]` spelling in `measures.dax` |
| Cross-filtering blanks cards | Auto-detected relationships | Delete all relationships in **Model** view |
| Fonts look different | Custom font missing | Theme uses `Segoe UI`, which is built into Windows Power BI Desktop |
