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
    tx = tx[~((tx["quantity"] == 0) & (tx["sales_value"] == 0))]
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
