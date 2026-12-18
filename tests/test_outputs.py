"""Automated verification suite for Grocery Retention Intelligence outputs and privacy rules."""

import os
import re
from pathlib import Path
import duckdb
import pandas as pd
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
SAMPLE_DIR = REPO_ROOT / "data" / "sample"
AGG_DIR = REPO_ROOT / "data" / "output_aggregated"
OUT_DIR = Path(os.environ.get("OUTPUT_FOLDER", str(REPO_ROOT / "outputs")))
DASH_DIR = OUT_DIR / "dashboards"


def test_aggregated_outputs_have_no_household_key():
    """Committed aggregated CSVs must never expose household_key."""
    csv_files = list(AGG_DIR.glob("*.csv"))
    assert len(csv_files) >= 17, "Expected at least 17 aggregated CSVs in data/output_aggregated"
    for csv_path in csv_files:
        df = pd.read_csv(csv_path, nrows=5)
        assert "household_key" not in df.columns, f"household_key found in {csv_path.name}"


def test_segment_shares_sum_to_100():
    """RFM segment household and sales shares must sum to ~100%."""
    for folder in [AGG_DIR, OUT_DIR]:
        seg_path = folder / "segment_summary.csv"
        if seg_path.exists():
            seg = pd.read_csv(seg_path)
            assert 99.5 <= seg["household_pct"].sum() <= 100.5
            assert 99.5 <= seg["sales_pct"].sum() <= 100.5


def test_sql_total_matches_pandas_total_on_sample():
    """Verify cleaning + DuckDB SQL total matches pandas total on sample data."""
    tx = pd.read_csv(SAMPLE_DIR / "transaction_data.csv")
    tx.columns = tx.columns.str.strip().str.lower()
    tx = tx.drop_duplicates()
    zero_all = (
        (tx["quantity"] == 0)
        & (tx["sales_value"] == 0)
        & (tx["retail_disc"] == 0)
        & (tx["coupon_disc"] == 0)
        & (tx["coupon_match_disc"] == 0)
    )
    tx = tx[~zero_all]
    pandas_total = float(tx["sales_value"].sum())

    con = duckdb.connect()
    con.register("tx", tx)
    sql_total = float(con.execute("SELECT ROUND(SUM(sales_value), 2) FROM tx").fetchone()[0])
    assert abs(pandas_total - sql_total) < 1.0


def test_churn_label_window_boundaries():
    """Day + 30 counts as active (no_purchase_next_30d=0); day + 31 counts as churn (1)."""
    con = duckdb.connect()
    sample_sales = pd.DataFrame(
        [
            {"household_key": 1, "basket_id": 10, "day": 100, "sales_value": 20.0},
            {"household_key": 1, "basket_id": 11, "day": 130, "sales_value": 15.0},  # day + 30 -> active (0)
            {"household_key": 2, "basket_id": 20, "day": 100, "sales_value": 25.0},
            {"household_key": 2, "basket_id": 21, "day": 131, "sales_value": 18.0},  # day + 31 -> no purchase in 30d (1)
        ]
    )
    con.register("sales", sample_sales)
    res = con.execute(
        """
        WITH past AS (
          SELECT household_key, 100 - MAX(day) AS days_since_last
          FROM sales WHERE day <= 100 AND day > 100 - 180
          GROUP BY household_key
        ),
        future AS (
          SELECT DISTINCT household_key FROM sales WHERE day > 100 AND day <= 130
        )
        SELECT p.household_key,
               CASE WHEN f.household_key IS NULL THEN 1 ELSE 0 END AS no_purchase_next_30d
        FROM past p LEFT JOIN future f USING (household_key)
        ORDER BY p.household_key
        """
    ).df()
    assert int(res.loc[res["household_key"] == 1, "no_purchase_next_30d"].iloc[0]) == 0
    assert int(res.loc[res["household_key"] == 2, "no_purchase_next_30d"].iloc[0]) == 1


def test_dashboards_exist_and_dimensions():
    """Committed and generated dashboard PNGs must be 1920x1080 and non-empty."""
    dirs_to_check = [REPO_ROOT / "docs" / "images"]
    if DASH_DIR.exists():
        dirs_to_check.append(DASH_DIR)
    for d in dirs_to_check:
        for fname in ["dashboard_1_sales.png", "dashboard_2_customers_marketing.png", "dashboard_3_product.png"]:
            p = d / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty: {p}"
            with Image.open(p) as im:
                assert im.size == (1920, 1080), f"{p} has size {im.size}, expected (1920, 1080)"
        pdf_p = d / "dashboards.pdf"
        assert pdf_p.exists() and pdf_p.stat().st_size > 0, f"Missing or empty: {pdf_p}"


def test_no_secret_like_strings_in_repo():
    """Ensure no API keys or .env files are present in tracked/repo files."""
    assert not (REPO_ROOT / ".env").exists(), ".env file must not exist in repo"
    for p in REPO_ROOT.rglob("*"):
        if p.is_file() and ".git" not in p.parts and p.suffix in {".py", ".md", ".sql", ".yml", ".ipynb", ".csv"}:
            txt = p.read_text(encoding="utf-8", errors="ignore")
            assert ("AI" + "za") not in txt, f"Google API key pattern found in {p}"
            assert not re.search(r"GEMINI_API_KEY=[A-Za-z0-9_\-]{10,}", txt), f"GEMINI_API_KEY value found in {p}"


def test_dashboard_manifest_matches_csvs():
    """Verify every number in dashboard_manifest.json matches data/output_aggregated CSVs."""
    import json
    manifest_path = REPO_ROOT / "docs" / "images" / "dashboard_manifest.json"
    assert manifest_path.exists(), "dashboard_manifest.json missing"
    m = json.loads(manifest_path.read_text(encoding="utf-8"))

    kpi = pd.read_csv(AGG_DIR / "kpi_overall.csv").iloc[0]
    assert m["total_sales"]["value"] == round(float(kpi["total_sales"]), 2)
    assert m["baskets"]["value"] == int(kpi["baskets"])
    assert m["households"]["value"] == int(kpi["households"])
    assert m["avg_basket_value"]["value"] == round(float(kpi["avg_basket_value"]), 2)
    assert m["total_discount"]["value"] == round(float(kpi["total_discount"]), 2)

    km = pd.read_csv(AGG_DIR / "key_metrics.csv").set_index("metric")["value"]
    assert m["discount_rate_pct"]["value"] == round(float(km["Discounts as % of sales before discount"]), 1)
    assert m["top_20_pct_sales"]["value"] == round(float(km["% of sales from top 20% of households"]), 1)
    assert m["dormant_households"]["value"] == int(km["Dormant households (no purchase in 60+ days)"])
    assert m["coupon_redemption_pct"]["value"] == round(float(km["Coupon redemption % (household-campaign targets)"]), 1)

    seg = pd.read_csv(AGG_DIR / "segment_summary.csv").set_index("segment")
    assert m["champions_household_pct"]["value"] == round(float(seg.loc["Champions", "household_pct"]), 1)
    assert m["champions_sales_pct"]["value"] == round(float(seg.loc["Champions", "sales_pct"]), 1)

    churn = pd.read_csv(AGG_DIR / "churn_model_results.csv")
    assert m["baseline_roc_auc"]["value"] == round(float(churn.iloc[0]["roc_auc"]), 3)
    assert m["model_roc_auc"]["value"] == round(float(churn.iloc[1]["roc_auc"]), 3)
    assert m["baseline_precision_top_10_pct"]["value"] == round(float(churn.iloc[0]["precision_top_10pct"]) * 100, 1)
    assert m["model_precision_top_10_pct"]["value"] == round(float(churn.iloc[1]["precision_top_10pct"]) * 100, 1)

    rec = pd.read_csv(AGG_DIR / "recommendation_results.csv").set_index("method")["hit_rate_at_5"]
    assert m["popularity_hit_rate_at_5_pct"]["value"] == round(float(rec["Popularity baseline"]) * 100, 1)
    assert m["rules_hit_rate_at_5_pct"]["value"] == round(float(rec["Association rules"]) * 100, 1)

    ba = pd.read_csv(AGG_DIR / "buy_again_results.csv").set_index("method")["precision_at_5_pct"]
    assert m["most_popular_precision_at_5_pct"]["value"] == round(float(ba["Most popular 5"]), 1)
    assert m["buy_again_precision_at_5_pct"]["value"] == round(float(ba["Buy again (own top 5)"]), 1)

    ab = pd.read_csv(AGG_DIR / "ab_test_plan.csv").set_index("item")["value"]
    assert m["ab_treatment_households"]["value"] == int(float(ab["Treatment households"]))
    assert m["ab_control_households"]["value"] == int(float(ab["Control households"]))
    assert m["ab_baseline_rate_pct"]["value"] == round(float(ab["Expected rate without action %"]), 1)
    assert m["ab_mde_pp"]["value"] == round(float(ab["Smallest detectable difference (percentage points)"]), 1)

    cr = pd.read_csv(AGG_DIR / "coupon_redemption.csv")
    assert m["redemption_campaigns_count"]["value"] == int(cr["campaign"].nunique())
    ds = pd.read_csv(AGG_DIR / "discount_by_segment.csv")
    assert m["discount_seg_min_pct"]["value"] == round(float(ds["discount_pct"].min()), 1)
    assert m["discount_seg_max_pct"]["value"] == round(float(ds["discount_pct"].max()), 1)
    kp = pd.read_csv(AGG_DIR / "kpi_period.csv")
    assert m["complete_periods_plotted"]["value"] == int(len(kp[(kp["period"] >= 5) & (kp["days_in_period"] == 30)]))


def test_powerbi_kit_structure_and_privacy():
    """Verify all required powerbi/ files exist and contain no household_key, local paths, or secrets."""
    pbi = REPO_ROOT / "powerbi"
    required_files = [
        "README.md", "BUILD_GUIDE.md", "powerquery/load_tables.m", "model/data_model.md",
        "dax/measures.dax", "dax/calculated_columns.dax", "theme/grocery_theme.json",
        "pages/page1_sales.md", "pages/page2_customers_marketing.md", "pages/page3_product.md",
        "validation/validation_values.csv", "validation/VALIDATION_CHECKLIST.md",
        "screenshots/README.md", "screenshots/.gitkeep",
    ]
    for rel in required_files:
        assert (pbi / rel).exists(), f"Missing Power BI kit file: powerbi/{rel}"

    for p in pbi.rglob("*"):
        if p.is_file() and p.name != ".gitkeep":
            txt = p.read_text(encoding="utf-8", errors="ignore")
            assert "household_key" not in txt, f"household_key found in {p}"
            assert not re.search(r"G:" + r"\\", txt), f"Drive path found in {p}"
            assert not re.search(r"C:" + r"\\Users", txt, re.I), f"Local user path found in {p}"
            assert ("AI" + "za") not in txt, f"API key pattern in {p}"
            assert "@gmail.com" not in txt.lower(), f"Personal email found in {p}"


def test_powerbi_theme_and_dax_references():
    """Verify Power BI theme JSON and every Table[column] & numeric aggregation in DAX."""
    import json
    pbi = REPO_ROOT / "powerbi"
    theme = json.loads((pbi / "theme" / "grocery_theme.json").read_text(encoding="utf-8"))
    for k in ["name", "dataColors", "background", "foreground", "tableAccent", "good", "neutral", "bad", "textClasses", "visualStyles"]:
        assert k in theme, f"Missing theme key: {k}"

    csv_dfs = {p.stem: pd.read_csv(p) for p in AGG_DIR.glob("*.csv")}
    for dax_name in ["measures.dax", "calculated_columns.dax"]:
        code = "\n".join(
            l for l in (pbi / "dax" / dax_name).read_text(encoding="utf-8").splitlines()
            if not l.lstrip().startswith("//")
        )
        for tbl, col in re.findall(r"([A-Za-z_][A-Za-z0-9_]*)\[([A-Za-z0-9_]+)\]", code):
            assert tbl in csv_dfs, f"Unknown table '{tbl}' in {dax_name}"
            assert col in csv_dfs[tbl].columns, f"Unknown column '{tbl}[{col}]' in {dax_name}"
        for tbl, col in re.findall(r"\b(?:SUM|AVERAGE|MIN|MAX)\(\s*([A-Za-z_][A-Za-z0-9_]*)\[([A-Za-z0-9_]+)\]\s*\)", code):
            assert pd.api.types.is_numeric_dtype(csv_dfs[tbl][col]), f"Non-numeric {tbl}[{col}] in {dax_name}"
        assert code.count("(") == code.count(")")
        assert code.count('"') % 2 == 0


def test_powerbi_validation_values_match_csvs():
    """Verify powerbi/validation/validation_values.csv matches pandas recomputations from aggregated CSVs."""
    val_df = pd.read_csv(REPO_ROOT / "powerbi" / "validation" / "validation_values.csv").set_index("measure")["expected_value"]
    kpi = pd.read_csv(AGG_DIR / "kpi_overall.csv").iloc[0]
    cr = pd.read_csv(AGG_DIR / "coupon_redemption.csv")
    ds = pd.read_csv(AGG_DIR / "discount_by_segment.csv")
    ab = pd.read_csv(AGG_DIR / "ab_test_plan.csv").set_index("item")["value"]

    assert round(float(val_df["Total Sales"]), 2) == round(float(kpi["total_sales"]), 2)
    assert int(val_df["Baskets"]) == int(kpi["baskets"])
    assert round(float(val_df["Discount Rate"]), 1) == round(100 * float(kpi["total_discount"]) / (float(kpi["total_sales"]) + float(kpi["total_discount"])), 1)
    assert int(val_df["Campaigns Counted"]) == int(cr["campaign"].nunique())
    assert round(float(val_df["Discount Min %"]), 1) == round(float(ds["discount_pct"].min()), 1)
    assert round(float(val_df["Discount Max %"]), 1) == round(float(ds["discount_pct"].max()), 1)
    assert round(float(val_df["AB Baseline Rate"]), 1) == round(float(ab["Expected rate without action %"]), 1)
