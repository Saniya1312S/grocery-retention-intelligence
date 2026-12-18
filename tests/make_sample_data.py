"""Generate a tiny synthetic dataset with the dunnhumby schema for CI and offline testing.

Includes edge cases to exercise cleaning and filtering rules:
- Exact duplicate transaction rows
- Zero-quantity and zero-sales rows
- High-quantity rows (QUANTITY > 100)
- Fuel (KIOSK-GAS), miscellaneous (MISC SALES TRAN), alcohol (SPIRITS), and tobacco (TOBACCO)
"""

from pathlib import Path
import numpy as np
import pandas as pd


def generate_sample_data(output_dir: Path, seed: int = 42) -> None:
    """Create synthetic dunnhumby-schema CSV files in output_dir."""
    rng = np.random.default_rng(seed)
    output_dir.mkdir(parents=True, exist_ok=True)

    # 1. Product catalog (30 products across grocery, fuel, misc, alcohol, tobacco)
    categories = [
        ("GROCERY", "SOFT DRINKS", "CARBONATED"),
        ("GROCERY", "FLUID MILK PRODUCTS", "WHITE MILK"),
        ("GROCERY", "BAKED BREAD/BUNS/ROLLS", "WHITE BREAD"),
        ("PRODUCE", "FRESH VEGETABLES", "TOMATOES"),
        ("PRODUCE", "FRESH FRUIT", "BANANAS"),
        ("MEAT", "BEEF", "GROUND BEEF"),
        ("GROCERY", "CHEESE", "SHREDDED CHEESE"),
        ("GROCERY", "BAG SNACKS", "POTATO CHIPS"),
        ("GROCERY", "YOGURT", "GREEK YOGURT"),
        ("GROCERY", "EGGS", "LARGE EGGS"),
        ("GROCERY", "PASTA", "DRY PASTA"),
        ("GROCERY", "COFFEE", "GROUND COFFEE"),
        ("KIOSK-GAS", "FUEL", "UNLEADED GAS"),
        ("MISC SALES TRAN", "COUPON/MISC", "MISC ITEM"),
        ("SPIRITS", "LIQUOR", "WHISKEY"),
        ("GROCERY", "TOBACCO", "CIGARETTES"),
    ]
    products = []
    pid = 1001
    for dept, comm, sub in categories:
        for i in range(2):
            products.append(
                {
                    "PRODUCT_ID": pid,
                    "MANUFACTURER": 100 + (pid % 10),
                    "DEPARTMENT": f" {dept} " if i == 0 else dept,  # test text trimming
                    "BRAND": "National" if i == 0 else "Private",
                    "COMMODITY_DESC": comm,
                    "SUB_COMMODITY_DESC": sub,
                    "CURR_SIZE_OF_PRODUCT": "16 OZ",
                }
            )
            pid += 1
    # Add one product with empty text to exercise empty -> UNKNOWN cleaning
    products.append(
        {
            "PRODUCT_ID": pid,
            "MANUFACTURER": 999,
            "DEPARTMENT": "",
            "BRAND": "Private",
            "COMMODITY_DESC": "   ",
            "SUB_COMMODITY_DESC": "",
            "CURR_SIZE_OF_PRODUCT": "",
        }
    )
    product_df = pd.DataFrame(products)
    product_df.to_csv(output_dir / "product.csv", index=False)

    # 2. Households (80 synthetic households)
    n_hh = 80
    hh_keys = np.arange(1, n_hh + 1)
    demo_hh = hh_keys[:50]
    hh_demo = pd.DataFrame(
        {
            "classification_1": rng.choice(["A", "B", "C"], size=len(demo_hh)),
            "classification_2": rng.choice(["25-34", "35-44", "45-54"], size=len(demo_hh)),
            "classification_3": rng.choice(["1", "2", "3+"], size=len(demo_hh)),
            "HOMEOWNER_DESC": rng.choice(["Homeowner", "Renter", "Unknown"], size=len(demo_hh)),
            "classification_5": rng.choice(["Married", "Single"], size=len(demo_hh)),
            "classification_4": rng.choice(["35-49K", "50-74K", "75-99K"], size=len(demo_hh)),
            "KID_CATEGORY_DESC": rng.choice(["None/Unknown", "1", "2"], size=len(demo_hh)),
            "household_key": demo_hh,
        }
    )
    hh_demo.to_csv(output_dir / "hh_demographic.csv", index=False)

    # 3. Campaigns (3 campaigns across days 1..360)
    campaign_desc = pd.DataFrame(
        [
            {"DESCRIPTION": "TypeA", "CAMPAIGN": 1, "START_DAY": 120, "END_DAY": 160},
            {"DESCRIPTION": "TypeB", "CAMPAIGN": 2, "START_DAY": 200, "END_DAY": 240},
            {"DESCRIPTION": "TypeA", "CAMPAIGN": 3, "START_DAY": 280, "END_DAY": 320},
        ]
    )
    campaign_desc.to_csv(output_dir / "campaign_desc.csv", index=False)

    camp_rows = []
    for c_id, desc in [(1, "TypeA"), (2, "TypeB"), (3, "TypeA")]:
        targeted = rng.choice(hh_keys, size=25, replace=False)
        for hh in targeted:
            camp_rows.append({"DESCRIPTION": desc, "household_key": int(hh), "CAMPAIGN": c_id})
    campaign_table = pd.DataFrame(camp_rows)
    campaign_table.to_csv(output_dir / "campaign_table.csv", index=False)

    # 4. Coupons & redemptions
    coupon_rows = []
    for c_id in [1, 2, 3]:
        for idx in range(5):
            coupon_rows.append(
                {
                    "COUPON_UPC": 500000 + c_id * 10 + idx,
                    "PRODUCT_ID": int(product_df["PRODUCT_ID"].iloc[idx]),
                    "CAMPAIGN": c_id,
                }
            )
    coupon_df = pd.DataFrame(coupon_rows)
    coupon_df.to_csv(output_dir / "coupon.csv", index=False)

    redempt_rows = []
    for _, row in campaign_table.sample(n=12, random_state=seed).iterrows():
        c_id = int(row["CAMPAIGN"])
        start_day = int(campaign_desc.loc[campaign_desc["CAMPAIGN"] == c_id, "START_DAY"].iloc[0])
        redempt_rows.append(
            {
                "household_key": int(row["household_key"]),
                "DAY": start_day + int(rng.integers(1, 25)),
                "COUPON_UPC": 500000 + c_id * 10,
                "CAMPAIGN": c_id,
            }
        )
    pd.DataFrame(redempt_rows).to_csv(output_dir / "coupon_redempt.csv", index=False)

    # 5. Transactions (days 1..360, with churned, dormant, and active patterns)
    tx_rows = []
    basket_id = 100000
    all_pids = product_df["PRODUCT_ID"].tolist()
    grocery_pids = product_df.loc[
        ~product_df["DEPARTMENT"].str.strip().isin(["KIOSK-GAS", "MISC SALES TRAN", "SPIRITS", ""]),
        "PRODUCT_ID",
    ].tolist()

    for hh in hh_keys:
        # 20% dormant (stop before day 280), 25% churn-prone (sparser late visits), 55% active
        if hh <= 16:
            max_day = 270
            n_baskets = int(rng.integers(5, 12))
        elif hh <= 36:
            max_day = 330
            n_baskets = int(rng.integers(6, 14))
        else:
            max_day = 360
            n_baskets = int(rng.integers(12, 24))

        visit_days = sorted(rng.integers(1, max_day + 1, size=n_baskets).tolist())
        # Ensure late visits for active households so some are active in last 60 days and churn/no-churn varies
        if hh > 36 and max(visit_days) < 310:
            visit_days.append(int(rng.integers(315, 358)))

        for d in visit_days:
            basket_id += 1
            store_id = int(rng.choice([101, 102, 103]))
            n_items = int(rng.integers(2, 6))
            chosen_pids = rng.choice(grocery_pids, size=min(n_items, len(grocery_pids)), replace=False)
            for p in chosen_pids:
                qty = int(rng.integers(1, 4))
                val = round(float(rng.uniform(2.0, 18.0)) * qty, 2)
                disc = round(-float(rng.uniform(0.0, 0.25)) * val, 2)
                tx_rows.append(
                    {
                        "household_key": int(hh),
                        "BASKET_ID": basket_id,
                        "DAY": int(d),
                        "PRODUCT_ID": int(p),
                        "QUANTITY": qty,
                        "SALES_VALUE": val,
                        "STORE_ID": store_id,
                        "RETAIL_DISC": disc,
                        "TRANS_TIME": int(rng.integers(800, 2100)),
                        "WEEK_NO": int((d - 1) // 7 + 1),
                        "COUPON_DISC": 0.0,
                        "COUPON_MATCH_DISC": 0.0,
                    }
                )

    # Inject edge cases to exercise cleaning & filtering rules:
    # (a) Fuel & Misc & Alcohol & Unknown product transactions
    for idx, p in enumerate(all_pids[-5:]):
        basket_id += 1
        tx_rows.append(
            {
                "household_key": 45 + idx,
                "BASKET_ID": basket_id,
                "DAY": 250 + idx * 10,
                "PRODUCT_ID": int(p),
                "QUANTITY": 1,
                "SALES_VALUE": 25.50,
                "STORE_ID": 101,
                "RETAIL_DISC": 0.0,
                "TRANS_TIME": 1200,
                "WEEK_NO": int((250 + idx * 10 - 1) // 7 + 1),
                "COUPON_DISC": 0.0,
                "COUPON_MATCH_DISC": 0.0,
            }
        )

    # (b) Zero-quantity and zero-sales rows (should be dropped by cleaning)
    tx_rows.append(
        {
            "household_key": 50,
            "BASKET_ID": basket_id + 1,
            "DAY": 200,
            "PRODUCT_ID": int(grocery_pids[0]),
            "QUANTITY": 0,
            "SALES_VALUE": 0.0,
            "STORE_ID": 101,
            "RETAIL_DISC": 0.0,
            "TRANS_TIME": 1300,
            "WEEK_NO": 29,
            "COUPON_DISC": 0.0,
            "COUPON_MATCH_DISC": 0.0,
        }
    )

    # (c) High-quantity row (QUANTITY > 100, should be kept and flagged)
    tx_rows.append(
        {
            "household_key": 51,
            "BASKET_ID": basket_id + 2,
            "DAY": 210,
            "PRODUCT_ID": int(grocery_pids[1]),
            "QUANTITY": 125,
            "SALES_VALUE": 125.0,
            "STORE_ID": 102,
            "RETAIL_DISC": -10.0,
            "TRANS_TIME": 1400,
            "WEEK_NO": 30,
            "COUPON_DISC": 0.0,
            "COUPON_MATCH_DISC": 0.0,
        }
    )

    # (d) Exact duplicate rows (should be dropped by cleaning)
    tx_rows.append(dict(tx_rows[0]))
    tx_rows.append(dict(tx_rows[1]))

    tx_df = pd.DataFrame(tx_rows)
    tx_df.to_csv(output_dir / "transaction_data.csv", index=False)
    print(f"Generated synthetic sample dataset in {output_dir}: {len(tx_df)} transaction rows, {len(product_df)} products.")


if __name__ == "__main__":
    default_out = Path(__file__).resolve().parent.parent / "data" / "sample"
    generate_sample_data(default_out)
