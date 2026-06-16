"""
Reshape: Kaggle Retail Sales Dataset → Cleo AI POC CSV format
Dataset: mohammadtalib786/retail-sales-dataset
Columns in: Transaction ID, Date, Customer ID, Gender, Age,
            Product Category, Quantity, Price per Unit, Total Amount
Columns out: SKU, Product, Sales, Stock, ReorderPoint, LeadTimeDays, UnitCost
"""

import pandas as pd
import numpy as np

# ── 1. Load ──────────────────────────────────────────────────────────────────
df = pd.read_csv("retail_sales.csv")
print(f"Loaded {len(df)} rows, columns: {list(df.columns)}")

# ── 2. Normalise column names (strip spaces, lowercase) ───────────────────────
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Expected columns after normalisation:
# transaction_id, date, customer_id, gender, age,
# product_category, quantity, price_per_unit, total_amount

# ── 3. Parse dates and filter to most recent 52 weeks ─────────────────────────
df["date"] = pd.to_datetime(df["date"])
cutoff = df["date"].max() - pd.DateOffset(weeks=52)
df = df[df["date"] >= cutoff]
print(f"After 52-week filter: {len(df)} rows")

# ── 4. Aggregate to weekly sales per product ──────────────────────────────────
df["week"] = df["date"].dt.to_period("W")

weekly = (
    df.groupby(["product_category", "week"])["quantity"]
    .sum()
    .reset_index()
)

# Mean weekly units sold per category
avg_weekly = (
    weekly.groupby("product_category")["quantity"]
    .mean()
    .round(1)
    .reset_index()
    .rename(columns={"quantity": "weekly_avg_sales"})
)

# Mean unit price per category
avg_price = (
    df.groupby("product_category")["price_per_unit"]
    .mean()
    .round(2)
    .reset_index()
    .rename(columns={"price_per_unit": "unit_cost"})
)

summary = avg_weekly.merge(avg_price, on="product_category")

# ── 5. Derive inventory columns ───────────────────────────────────────────────
# These are estimated using standard retail inventory formulas.
# In a real Phase 0 audit these would come from the ERP/POS system.

# Lead time: assumed by category (days) — edit these if you have real data
LEAD_TIMES = {
    "Electronics":   14,
    "Clothing":      10,
    "Beauty":         7,
    "default":       10,
}

def get_lead_time(category):
    return LEAD_TIMES.get(category, LEAD_TIMES["default"])

summary["lead_time_days"] = summary["product_category"].apply(get_lead_time)

# Reorder point = (weekly_avg_sales / 7) * lead_time_days * 1.2 safety buffer
summary["reorder_point"] = (
    (summary["weekly_avg_sales"] / 7) * summary["lead_time_days"] * 1.2
).round(0).astype(int)

# Current stock: simulate a realistic mix — some healthy, some at risk
# Real version: pull from ERP stock snapshot
np.random.seed(42)
stock_multipliers = np.random.choice(
    [0.3, 0.5, 0.8, 1.5, 2.5],   # low / borderline / healthy / overstock
    size=len(summary),
    p=[0.15, 0.20, 0.35, 0.20, 0.10]
)
summary["stock"] = (summary["weekly_avg_sales"] * stock_multipliers * 2).round(0).astype(int)
summary["stock"] = summary["stock"].clip(lower=1)  # no negatives

# ── 6. Build SKU codes and product names ──────────────────────────────────────
summary = summary.reset_index(drop=True)
summary["sku"] = ["SKU-" + str(i + 1).zfill(3) for i in range(len(summary))]
summary["product"] = summary["product_category"] + " (aggregated)"

# ── 7. Select and rename for POC format ──────────────────────────────────────
poc = summary[[
    "sku",
    "product",
    "weekly_avg_sales",
    "stock",
    "reorder_point",
    "lead_time_days",
    "unit_cost",
]].rename(columns={
    "weekly_avg_sales": "Sales",
    "stock":            "Stock",
    "reorder_point":    "ReorderPoint",
    "lead_time_days":   "LeadTimeDays",
    "unit_cost":        "UnitCost",
    "sku":              "SKU",
    "product":          "Product",
})

# ── 8. Export ─────────────────────────────────────────────────────────────────
out_path = "kaggle_poc_data.csv"
poc.to_csv(out_path, index=False)
print(f"\nExported {len(poc)} rows to {out_path}")
print("\nPreview:")
print(poc.to_string(index=False))

# ── 9. Audit note (print for transparency) ───────────────────────────────────
print("""
─────────────────────────────────────────────────────
WHAT IS REAL vs ESTIMATED IN THIS FILE
─────────────────────────────────────────────────────
Sales (weekly avg)  → REAL: aggregated from Kaggle transaction-level quantity data
UnitCost            → REAL: averaged from Kaggle price_per_unit column
Stock               → ESTIMATED: no stock snapshot in Kaggle dataset
ReorderPoint        → DERIVED: formula-based (lead time × daily sales × 1.2 buffer)
LeadTimeDays        → ASSUMED: retail category benchmarks, not from ERP

In a Phase 0 audit, Stock and LeadTimeDays would be pulled from Cleo's ERP.
─────────────────────────────────────────────────────
""")
