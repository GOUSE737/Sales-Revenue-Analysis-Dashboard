"""
Sales & Revenue Analysis Dashboard
Step 3+4: EDA & KPI Analysis
"""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import os, warnings
warnings.filterwarnings("ignore")

df = pd.read_csv("/home/claude/sales_dashboard/data/cleaned_sales_data.csv", parse_dates=["Order_Date"])
df = df.dropna(subset=["Revenue","Profit"])

OUT = "/home/claude/sales_dashboard/outputs"
os.makedirs(OUT, exist_ok=True)

PALETTE = ["#1a3a5c","#2e6fa3","#f39c12","#e74c3c","#27ae60","#8e44ad","#16a085","#d35400"]
sns.set_theme(style="whitegrid", palette=PALETTE)
plt.rcParams.update({"font.family":"DejaVu Sans","axes.titlesize":13,"axes.labelsize":11})

# ── KPI Summary ───────────────────────────────────────────────────────────────
total_revenue = df["Revenue"].sum()
total_profit  = df["Profit"].sum()
total_orders  = df["Order_ID"].nunique()
avg_order_val = df["Revenue"].mean()
profit_margin = total_profit / total_revenue * 100
total_qty     = df["Quantity"].sum()

print("="*55)
print("         SALES & REVENUE KPI SUMMARY")
print("="*55)
print(f"  Total Revenue        : ₹{total_revenue:>15,.0f}")
print(f"  Total Profit         : ₹{total_profit:>15,.0f}")
print(f"  Profit Margin        :  {profit_margin:>14.1f}%")
print(f"  Total Orders         :  {total_orders:>15,}")
print(f"  Avg Order Value      : ₹{avg_order_val:>15,.0f}")
print(f"  Total Units Sold     :  {total_qty:>15,}")
print("="*55)

# ── 1. Monthly Revenue Trend ──────────────────────────────────────────────────
monthly = df.groupby(["Order_Year","Order_Month"])[["Revenue","Profit"]].sum().reset_index()
monthly["Period"] = monthly.apply(lambda r: f"{int(r['Order_Year'])}-{int(r['Order_Month']):02d}", axis=1)
monthly.sort_values("Period", inplace=True)

fig, ax = plt.subplots(figsize=(14,5))
ax.fill_between(monthly["Period"], monthly["Revenue"]/1e6, alpha=0.15, color=PALETTE[1])
ax.plot(monthly["Period"], monthly["Revenue"]/1e6, marker="o", color=PALETTE[1], lw=2.2, ms=4, label="Revenue")
ax.plot(monthly["Period"], monthly["Profit"]/1e6, marker="s", color=PALETTE[2], lw=2, ms=4, ls="--", label="Profit")
ax.set_title("Monthly Revenue & Profit Trend (2023–2024)", fontweight="bold", pad=12)
ax.set_xlabel("Month"); ax.set_ylabel("Amount (₹ Millions)")
ax.yaxis.set_major_formatter(mtick.FormatStrFormatter("₹%.1fM"))
plt.xticks(rotation=45, ha="right")
ax.legend(); plt.tight_layout()
fig.savefig(f"{OUT}/01_monthly_revenue_trend.png", dpi=140)
plt.close()

# ── 2. Revenue by Category ────────────────────────────────────────────────────
cat = df.groupby("Product_Category")["Revenue"].sum().sort_values()
fig, ax = plt.subplots(figsize=(9,5))
bars = ax.barh(cat.index, cat.values/1e6, color=PALETTE[:len(cat)])
ax.bar_label(bars, labels=[f"₹{v/1e6:.1f}M" for v in cat.values], padding=5, fontsize=9)
ax.set_title("Total Revenue by Product Category", fontweight="bold", pad=12)
ax.set_xlabel("Revenue (₹ Millions)")
plt.tight_layout(); fig.savefig(f"{OUT}/02_revenue_by_category.png", dpi=140); plt.close()

# ── 3. Profit Margin by Category ─────────────────────────────────────────────
cat_kpi = df.groupby("Product_Category").agg(Revenue=("Revenue","sum"), Profit=("Profit","sum")).reset_index()
cat_kpi["Margin"] = cat_kpi["Profit"]/cat_kpi["Revenue"]*100

fig, ax = plt.subplots(figsize=(9,5))
colors = [PALETTE[3] if m < 25 else PALETTE[4] for m in cat_kpi["Margin"]]
bars = ax.bar(cat_kpi["Product_Category"], cat_kpi["Margin"], color=colors, edgecolor="white")
ax.bar_label(bars, labels=[f"{v:.1f}%" for v in cat_kpi["Margin"]], padding=3, fontsize=9)
ax.set_title("Profit Margin by Category", fontweight="bold", pad=12)
ax.set_ylabel("Profit Margin (%)"); ax.set_ylim(0, 50)
plt.xticks(rotation=20, ha="right")
plt.tight_layout(); fig.savefig(f"{OUT}/03_profit_margin_category.png", dpi=140); plt.close()

# ── 4. Region-wise Revenue ────────────────────────────────────────────────────
region = df.groupby("Region")[["Revenue","Profit","Quantity"]].sum().reset_index().sort_values("Revenue", ascending=False)
fig, axes = plt.subplots(1,2, figsize=(12,5))
axes[0].pie(region["Revenue"], labels=region["Region"], autopct="%1.1f%%",
            colors=PALETTE[:len(region)], startangle=140, pctdistance=0.82)
axes[0].set_title("Revenue Share by Region", fontweight="bold")
bars = axes[1].bar(region["Region"], region["Profit"]/1e6, color=PALETTE[:len(region)])
axes[1].bar_label(bars, labels=[f"₹{v/1e6:.1f}M" for v in region["Profit"]], padding=3, fontsize=9)
axes[1].set_title("Total Profit by Region", fontweight="bold")
axes[1].set_ylabel("Profit (₹ Millions)")
plt.tight_layout(); fig.savefig(f"{OUT}/04_region_analysis.png", dpi=140); plt.close()

# ── 5. Top 10 Products by Revenue ────────────────────────────────────────────
top_prod = df.groupby("Product_Name")["Revenue"].sum().nlargest(10).sort_values()
fig, ax = plt.subplots(figsize=(10,6))
bars = ax.barh(top_prod.index, top_prod.values/1e6, color=PALETTE[1])
ax.bar_label(bars, labels=[f"₹{v/1e6:.2f}M" for v in top_prod.values], padding=4, fontsize=9)
ax.set_title("Top 10 Products by Revenue", fontweight="bold", pad=12)
ax.set_xlabel("Revenue (₹ Millions)")
plt.tight_layout(); fig.savefig(f"{OUT}/05_top_products.png", dpi=140); plt.close()

# ── 6. Payment Method Distribution ───────────────────────────────────────────
pay = df["Payment_Method"].value_counts()
fig, ax = plt.subplots(figsize=(8,5))
wedges, texts, autotexts = ax.pie(pay.values, labels=pay.index, autopct="%1.1f%%",
    colors=PALETTE[:len(pay)], startangle=90, pctdistance=0.82)
ax.set_title("Payment Method Distribution", fontweight="bold", pad=12)
plt.tight_layout(); fig.savefig(f"{OUT}/06_payment_methods.png", dpi=140); plt.close()

# ── 7. Age Distribution ───────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(9,5))
ax.hist(df["Age"], bins=20, color=PALETTE[0], edgecolor="white", alpha=0.88)
ax.axvline(df["Age"].mean(), color=PALETTE[3], ls="--", lw=2, label=f"Mean: {df['Age'].mean():.0f}")
ax.set_title("Customer Age Distribution", fontweight="bold", pad=12)
ax.set_xlabel("Age"); ax.set_ylabel("Frequency"); ax.legend()
plt.tight_layout(); fig.savefig(f"{OUT}/07_age_distribution.png", dpi=140); plt.close()

# ── 8. Shipping Mode vs Delivery Status Heatmap ───────────────────────────────
pivot = df.groupby(["Shipping_Mode","Delivery_Status"]).size().unstack(fill_value=0)
fig, ax = plt.subplots(figsize=(9,5))
sns.heatmap(pivot, annot=True, fmt="d", cmap="Blues", linewidths=0.5, ax=ax)
ax.set_title("Shipping Mode vs Delivery Status Heatmap", fontweight="bold", pad=12)
plt.tight_layout(); fig.savefig(f"{OUT}/08_shipping_heatmap.png", dpi=140); plt.close()

# ── 9. Discount Impact on Profit ─────────────────────────────────────────────
disc_bins = pd.cut(df["Discount"], bins=[-0.01,0,0.1,0.2,0.3,1.0],
                   labels=["No Disc","0-10%","10-20%","20-30%","30%+"])
disc_agg = df.groupby(disc_bins)["Profit_Margin"].mean().reset_index()
fig, ax = plt.subplots(figsize=(8,5))
bars = ax.bar(disc_agg["Discount"].astype(str), disc_agg["Profit_Margin"], color=PALETTE)
ax.bar_label(bars, labels=[f"{v:.1f}%" for v in disc_agg["Profit_Margin"]], padding=3, fontsize=9)
ax.set_title("Avg Profit Margin by Discount Tier", fontweight="bold", pad=12)
ax.set_xlabel("Discount Band"); ax.set_ylabel("Avg Profit Margin (%)")
plt.tight_layout(); fig.savefig(f"{OUT}/09_discount_impact.png", dpi=140); plt.close()

# ── 10. Correlation Heatmap ───────────────────────────────────────────────────
num_cols = ["Age","Quantity","Unit_Price","Revenue","Cost","Profit","Discount","Profit_Margin"]
corr = df[num_cols].corr()
fig, ax = plt.subplots(figsize=(9,7))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, linewidths=0.5, ax=ax)
ax.set_title("Correlation Matrix — Numerical Features", fontweight="bold", pad=12)
plt.tight_layout(); fig.savefig(f"{OUT}/10_correlation_heatmap.png", dpi=140); plt.close()

# ── 11. State-wise Revenue (Top 12) ──────────────────────────────────────────
state_rev = df.groupby("State")["Revenue"].sum().nlargest(12).sort_values()
fig, ax = plt.subplots(figsize=(10,6))
bars = ax.barh(state_rev.index, state_rev.values/1e6, color=PALETTE[0])
ax.bar_label(bars, labels=[f"₹{v/1e6:.1f}M" for v in state_rev.values], padding=4, fontsize=9)
ax.set_title("Top 12 States by Revenue", fontweight="bold", pad=12)
ax.set_xlabel("Revenue (₹ Millions)")
plt.tight_layout(); fig.savefig(f"{OUT}/11_state_revenue.png", dpi=140); plt.close()

# ── 12. Quarterly Revenue ─────────────────────────────────────────────────────
qtr = df.groupby(["Order_Year","Order_Quarter"])[["Revenue","Profit"]].sum().reset_index()
qtr["Label"] = qtr.apply(lambda r: f"Q{int(r['Order_Quarter'])} {int(r['Order_Year'])}", axis=1)
fig, ax = plt.subplots(figsize=(10,5))
x = np.arange(len(qtr))
w = 0.38
ax.bar(x-w/2, qtr["Revenue"]/1e6, w, label="Revenue", color=PALETTE[1])
ax.bar(x+w/2, qtr["Profit"]/1e6, w, label="Profit", color=PALETTE[2])
ax.set_xticks(x); ax.set_xticklabels(qtr["Label"], rotation=15)
ax.set_title("Quarterly Revenue vs Profit", fontweight="bold", pad=12)
ax.set_ylabel("Amount (₹ Millions)"); ax.legend()
plt.tight_layout(); fig.savefig(f"{OUT}/12_quarterly_revenue.png", dpi=140); plt.close()

print(f"\n✅  12 visualisations saved to {OUT}/")

# ── Save KPI summary to txt ───────────────────────────────────────────────────
kpi_lines = [
    "SALES & REVENUE DASHBOARD — KPI SUMMARY",
    "="*55,
    f"Total Revenue        : ₹{total_revenue:,.0f}",
    f"Total Profit         : ₹{total_profit:,.0f}",
    f"Profit Margin        : {profit_margin:.2f}%",
    f"Total Orders         : {total_orders:,}",
    f"Avg Order Value (AOV): ₹{avg_order_val:,.0f}",
    f"Total Units Sold     : {total_qty:,}",
    "",
    "TOP CATEGORY BY REVENUE:",
]
for _, row in cat_kpi.sort_values("Revenue",ascending=False).iterrows():
    kpi_lines.append(f"  {row['Product_Category']:<22}: ₹{row['Revenue']:>12,.0f}  |  Margin: {row['Margin']:.1f}%")

kpi_lines += ["","TOP REGION BY REVENUE:"]
for _, row in region.iterrows():
    kpi_lines.append(f"  {row['Region']:<10}: ₹{row['Revenue']:>12,.0f}  |  Profit: ₹{row['Profit']:>10,.0f}")

with open(f"{OUT}/kpi_summary.txt","w") as f:
    f.write("\n".join(kpi_lines))

print("✅  KPI summary saved.")
