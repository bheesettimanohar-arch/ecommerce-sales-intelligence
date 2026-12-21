import pandas as pd
import numpy as np

# Note: Originally executed in Julius AI using q.cells("Sample___Superstore.csv").
# To run locally with pandas, replace the line below with:
# df = pd.read_csv("SampleSuperstore.csv")
df = q.cells("Sample___Superstore.csv")

# Clean core date and numeric columns
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
for c in ["Sales", "Profit", "Discount", "Quantity"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

# ==========================================
# 1. YoY Sales, Profit & Margin Analysis
# ==========================================
df["Year"] = df["Order Date"].dt.year

yoy = df.dropna(subset=["Year"]).groupby("Year").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order ID", "nunique"),
).reset_index()

yoy["Year"] = yoy["Year"].astype(int).astype(str)
yoy["Profit Margin"] = yoy["Profit"] / yoy["Sales"]
yoy["Sales YoY %"] = yoy["Sales"].pct_change()
yoy["Profit YoY %"] = yoy["Profit"].pct_change()

total_row = {
    "Year": "Total",
    "Sales": yoy["Sales"].sum(),
    "Profit": yoy["Profit"].sum(),
    "Orders": df["Order ID"].nunique(),
    "Profit Margin": yoy["Profit"].sum() / yoy["Sales"].sum(),
    "Sales YoY %": None,
    "Profit YoY %": None,
}

yoy_out = pd.concat([yoy, pd.DataFrame([total_row])], ignore_index=True)

for c in ["Sales", "Profit"]:
    yoy_out[c] = yoy_out[c].round(2)
for c in ["Profit Margin", "Sales YoY %", "Profit YoY %"]:
    yoy_out[c] = yoy_out[c].round(4)

print("=== 1. YoY Sales, Profit & Margin ===")
print(yoy_out)

# ==========================================
# 2. Category & Sub-Category Profit Analysis
# ==========================================
cat = (
    df.groupby(["Category", "Sub-Category"], as_index=False)
      .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
)
cat = cat.sort_values("Sales", ascending=False).reset_index(drop=True)
cat["Profit Margin"] = cat["Profit"] / cat["Sales"]
cat["Sales Share"] = cat["Sales"] / cat["Sales"].sum()

cat["Status"] = np.select(
    [cat["Profit"] < 0, cat["Profit Margin"] < 0.05, cat["Profit Margin"] < 0.10],
    ["Loss", "Very thin", "Thin"],
    default="Healthy",
)

cat["Sales"] = cat["Sales"].round(2)
cat["Profit"] = cat["Profit"].round(2)
cat["Profit Margin"] = cat["Profit Margin"].round(4)
cat["Sales Share"] = cat["Sales Share"].round(4)

print("\n=== 2. Category & Sub-Category Profit ===")
print(cat)

# ==========================================
# 3. Discount Threshold Analysis
# ==========================================
d = df.dropna(subset=["Sales", "Profit", "Discount"]).copy()
d = d[d["Sales"] > 0].copy()
d["Margin"] = d["Profit"] / d["Sales"]
d["Loss"] = d["Profit"] < 0

disc = (
    d.groupby("Discount")
     .agg(Lines=("Profit", "size"),
          Sales=("Sales", "sum"),
          Profit=("Profit", "sum"),
          Margin=("Margin", "mean"),
          LossRate=("Loss", "mean"))
     .reset_index()
     .sort_values("Discount")
)

disc["Share of Lines"] = disc["Lines"] / disc["Lines"].sum()
disc["Discount"] = (disc["Discount"] * 100).round(0).astype(int).astype(str) + "%"
disc["Sales"] = disc["Sales"].round(2)
disc["Profit"] = disc["Profit"].round(2)
disc["Margin"] = disc["Margin"].round(4)
disc["Share of Lines"] = disc["Share of Lines"].round(4)
disc["LossRate"] = disc["LossRate"].round(4)

disc_out = disc.rename(
    columns={
        "Discount": "Discount %",
        "LossRate": "Unprofitable Lines %",
        "Margin": "Avg Profit Margin",
    }
)

print("\n=== 3. Discount Threshold Analysis ===")
print(disc_out)

# ==========================================
# 4A. Sub-Category Discount Band Diagnostics
# ==========================================
subs = ["Tables", "Bookcases", "Chairs", "Furnishings", "Machines", "Storage"]
rows = []
for s in subs:
    x = d[d["Sub-Category"] == s]

    def band(lo, hi):
        b = x[(x["Discount"] >= lo) & (x["Discount"] <= hi)]
        return b["Profit"].sum() / b["Sales"].sum() if b["Sales"].sum() > 0 else np.nan

    x30 = x[x["Discount"] >= 0.30]
    rows.append({
        "Sub-Category": s,
        "Margin at 0%": band(0, 0),
        "Margin at 10-20%": band(0.01, 0.20),
        "Margin at 30%+": band(0.30, 1.0),
        "Sales at 30%+": x30["Sales"].sum(),
        "Profit at 30%+": x30["Profit"].sum(),
    })

sub_out = pd.DataFrame(rows)
sub_out["Sales at 30%+"] = sub_out["Sales at 30%+"].round(2)
sub_out["Profit at 30%+"] = sub_out["Profit at 30%+"].round(2)
for c in ["Margin at 0%", "Margin at 10-20%", "Margin at 30%+"]:
    sub_out[c] = sub_out[c].round(4)

print("\n=== 4A. Sub-Category Discount Band Diagnostics ===")
print(sub_out)

# ==========================================
# 4B. Customer Segment 30%+ Discount Zone
# ==========================================
lz = d[d["Discount"] >= 0.30]
zone_sales = lz["Sales"].sum()
zone_loss = lz["Profit"].sum()

seg = d.groupby("Segment").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
seg["Overall Margin"] = seg["Profit"] / seg["Sales"]
seg["Sales in 30%+ zone"] = lz.groupby("Segment")["Sales"].sum()
seg["Profit in 30%+ zone"] = lz.groupby("Segment")["Profit"].sum()
seg["Share of Zone Sales"] = seg["Sales in 30%+ zone"] / zone_sales
seg["Share of Zone Loss"] = seg["Profit in 30%+ zone"] / zone_loss
seg["Share of Segment Sales in Zone"] = seg["Sales in 30%+ zone"] / seg["Sales"]
seg = seg.fillna(0.0).sort_values("Profit in 30%+ zone").reset_index()

for c in ["Sales", "Profit", "Sales in 30%+ zone", "Profit in 30%+ zone"]:
    seg[c] = seg[c].round(2)
for c in ["Overall Margin", "Share of Zone Sales", "Share of Zone Loss", "Share of Segment Sales in Zone"]:
    seg[c] = seg[c].round(4)

print("\n=== 4B. Customer Segment 30%+ Discount Zone ===")
print(seg)
