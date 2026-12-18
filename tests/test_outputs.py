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
