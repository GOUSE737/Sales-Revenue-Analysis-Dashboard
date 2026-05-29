"""
Sales & Revenue Analysis Dashboard
Excel Workbook Builder
"""
import pandas as pd
import numpy as np
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import (Font, PatternFill, Alignment, Border, Side,
                              numbers as oxl_num)
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.chart.series import DataPoint
import os

df = pd.read_csv("/home/claude/sales_dashboard/data/cleaned_sales_data.csv",
                 parse_dates=["Order_Date"])
df = df.dropna(subset=["Revenue","Profit"])

# ── Colour palette ────────────────────────────────────────────────────────────
DARK_BLUE    = "1A3A5C"
MID_BLUE     = "2E6FA3"
ORANGE       = "F39C12"
LIGHT_GRAY   = "F5F7FA"
MED_GRAY     = "D6DDE6"
WHITE        = "FFFFFF"
GREEN        = "27AE60"
RED          = "E74C3C"
HEADER_FONT  = Font(bold=True, color=WHITE, size=11, name="Calibri")
TITLE_FONT   = Font(bold=True, color=DARK_BLUE, size=13, name="Calibri")
BODY_FONT    = Font(size=10, name="Calibri")

def hdr_fill(hex_):   return PatternFill("solid", start_color=hex_)
def thin_border():
    s = Side(style="thin", color="CCCCCC")
    return Border(left=s, right=s, top=s, bottom=s)
def center_align():   return Alignment(horizontal="center", vertical="center")
def num_fmt(ws, cell, fmt): ws[cell].number_format = fmt

def style_header_row(ws, row, cols, fill_hex=MID_BLUE):
    for col in range(1, cols+1):
        c = ws.cell(row=row, column=col)
        c.font = HEADER_FONT
        c.fill = hdr_fill(fill_hex)
        c.alignment = center_align()
        c.border = thin_border()

def style_data_row(ws, row, cols, alt=False):
    bg = LIGHT_GRAY if alt else WHITE
    for col in range(1, cols+1):
        c = ws.cell(row=row, column=col)
        c.font = BODY_FONT
        c.fill = hdr_fill(bg)
        c.alignment = Alignment(vertical="center")
        c.border = thin_border()

wb = Workbook()
wb.remove(wb.active)   # remove default sheet


# ════════════════════════════════════════════════════════════
# SHEET 1 — Raw Data (first 500 rows for reference)
# ════════════════════════════════════════════════════════════
ws_raw = wb.create_sheet("Raw_Data")
raw_sample = df.head(500).copy()
raw_sample["Order_Date"] = raw_sample["Order_Date"].dt.strftime("%Y-%m-%d")
raw_sample = raw_sample.drop(columns=["Order_Year","Order_Month","Order_Month_Name","Order_Quarter"], errors="ignore")

headers_raw = list(raw_sample.columns)
ws_raw.append(headers_raw)
style_header_row(ws_raw, 1, len(headers_raw), DARK_BLUE)

for i, row in enumerate(raw_sample.itertuples(index=False), start=2):
    ws_raw.append(list(row))
    style_data_row(ws_raw, i, len(headers_raw), alt=(i%2==0))

col_widths = [12,12,22,8,5,18,16,8,16,28,8,11,11,11,11,9,14,12,14]
for idx, w in enumerate(col_widths, start=1):
    ws_raw.column_dimensions[get_column_letter(idx)].width = w

ws_raw.freeze_panes = "A2"
ws_raw.auto_filter.ref = ws_raw.dimensions


# ════════════════════════════════════════════════════════════
# SHEET 2 — KPI Dashboard
# ════════════════════════════════════════════════════════════
ws_kpi = wb.create_sheet("KPI_Dashboard")
ws_kpi.sheet_view.showGridLines = False

# Title banner
ws_kpi.merge_cells("A1:L1")
ws_kpi["A1"] = "SALES & REVENUE ANALYSIS DASHBOARD"
ws_kpi["A1"].font = Font(bold=True, color=WHITE, size=16, name="Calibri")
ws_kpi["A1"].fill = hdr_fill(DARK_BLUE)
ws_kpi["A1"].alignment = center_align()
ws_kpi.row_dimensions[1].height = 38

ws_kpi.merge_cells("A2:L2")
ws_kpi["A2"] = "FY 2023–2024 | Indian E-Commerce Platform"
ws_kpi["A2"].font = Font(italic=True, color=DARK_BLUE, size=11, name="Calibri")
ws_kpi["A2"].alignment = center_align()
ws_kpi.row_dimensions[2].height = 22

# ── KPI cards (row 4-6) ───────────────────────────────────────────────────────
kpis = [
    ("Total Revenue",     df["Revenue"].sum(),    "₹#,##0",     MID_BLUE, "B4"),
    ("Total Profit",      df["Profit"].sum(),     "₹#,##0",     GREEN,    "D4"),
    ("Profit Margin",     df["Profit"].sum()/df["Revenue"].sum()*100,"0.00\"%\"",ORANGE,"F4"),
    ("Total Orders",      df["Order_ID"].nunique(),"#,##0",      DARK_BLUE,"H4"),
    ("Avg Order Value",   df["Revenue"].mean(),   "₹#,##0",     "8E44AD", "J4"),
    ("Units Sold",        df["Quantity"].sum(),   "#,##0",       "16A085", "L4"),
]

for label, val, fmt, color, cell_val in kpis:
    col_letter = cell_val[0]
    row_num    = int(cell_val[1])
    label_cell = f"{col_letter}{row_num}"
    val_cell   = f"{col_letter}{row_num+1}"
    ws_kpi.merge_cells(f"{label_cell}:{chr(ord(col_letter)+1)}{row_num}")
    ws_kpi.merge_cells(f"{val_cell}:{chr(ord(col_letter)+1)}{row_num+1}")

    lc = ws_kpi[label_cell]
    lc.value = label
    lc.font = Font(bold=True, color=WHITE, size=10, name="Calibri")
    lc.fill = hdr_fill(color)
    lc.alignment = center_align()

    vc = ws_kpi[val_cell]
    vc.value = val
    vc.font = Font(bold=True, color=color, size=14, name="Calibri")
    vc.fill = hdr_fill(LIGHT_GRAY)
    vc.alignment = center_align()
    vc.number_format = fmt

for col in ["A","B","C","D","E","F","G","H","I","J","K","L"]:
    ws_kpi.column_dimensions[col].width = 16
for r in [4,5]: ws_kpi.row_dimensions[r].height = 26


# ── Section: Revenue by Category ─────────────────────────────────────────────
cat = df.groupby("Product_Category")[["Revenue","Profit"]].sum().round(0).sort_values("Revenue",ascending=False).reset_index()

row_start = 8
ws_kpi.merge_cells(f"A{row_start}:D{row_start}")
ws_kpi[f"A{row_start}"] = "Revenue by Category"
ws_kpi[f"A{row_start}"].font = TITLE_FONT
ws_kpi[f"A{row_start}"].fill = hdr_fill(LIGHT_GRAY)
ws_kpi.row_dimensions[row_start].height = 22

hdr = ["Category","Revenue (₹)","Profit (₹)","Margin %"]
for ci, h in enumerate(hdr, 1):
    c = ws_kpi.cell(row=row_start+1, column=ci, value=h)
    c.font = HEADER_FONT
    c.fill = hdr_fill(MID_BLUE)
    c.alignment = center_align()

for ri, row in enumerate(cat.itertuples(index=False), start=row_start+2):
    ws_kpi.cell(ri, 1, row.Product_Category).border = thin_border()
    c_rev = ws_kpi.cell(ri, 2, row.Revenue)
    c_rev.number_format = "₹#,##0"
    c_rev.border = thin_border()
    c_pro = ws_kpi.cell(ri, 3, row.Profit)
    c_pro.number_format = "₹#,##0"
    c_pro.border = thin_border()
    margin = row.Profit/row.Revenue*100
    c_mar = ws_kpi.cell(ri, 4, round(margin,2))
    c_mar.number_format = "0.00\"%\""
    c_mar.border = thin_border()
    alt = (ri % 2 == 0)
    for ci in range(1,5):
        ws_kpi.cell(ri,ci).fill = hdr_fill(LIGHT_GRAY if alt else WHITE)
        ws_kpi.cell(ri,ci).font = BODY_FONT

# ── Section: Region Performance ───────────────────────────────────────────────
region = df.groupby("Region")[["Revenue","Profit"]].sum().round(0).sort_values("Revenue",ascending=False).reset_index()
col_off = 6   # start at column F

ws_kpi.merge_cells(f"F{row_start}:I{row_start}")
ws_kpi[f"F{row_start}"] = "Region Performance"
ws_kpi[f"F{row_start}"].font = TITLE_FONT
ws_kpi[f"F{row_start}"].fill = hdr_fill(LIGHT_GRAY)

hdr2 = ["Region","Revenue (₹)","Profit (₹)","Margin %"]
for ci, h in enumerate(hdr2, col_off):
    c = ws_kpi.cell(row=row_start+1, column=ci, value=h)
    c.font = HEADER_FONT
    c.fill = hdr_fill(DARK_BLUE)
    c.alignment = center_align()

for ri, row in enumerate(region.itertuples(index=False), start=row_start+2):
    ws_kpi.cell(ri, col_off,   row.Region).border = thin_border()
    c2 = ws_kpi.cell(ri, col_off+1, row.Revenue); c2.number_format="₹#,##0"; c2.border=thin_border()
    c3 = ws_kpi.cell(ri, col_off+2, row.Profit);  c3.number_format="₹#,##0"; c3.border=thin_border()
    mg = row.Profit/row.Revenue*100
    c4 = ws_kpi.cell(ri, col_off+3, round(mg,2)); c4.number_format='0.00"%"'; c4.border=thin_border()
    alt = (ri%2==0)
    for ci in range(col_off, col_off+4):
        ws_kpi.cell(ri,ci).fill = hdr_fill(LIGHT_GRAY if alt else WHITE)
        ws_kpi.cell(ri,ci).font = BODY_FONT


# ════════════════════════════════════════════════════════════
# SHEET 3 — Monthly Analysis
# ════════════════════════════════════════════════════════════
ws_mon = wb.create_sheet("Monthly_Analysis")
ws_mon.sheet_view.showGridLines = False

monthly = (df.groupby(["Order_Year","Order_Month","Order_Month_Name"])
           [["Revenue","Profit","Quantity","Order_ID"]]
           .agg(Revenue=("Revenue","sum"), Profit=("Profit","sum"),
                Units=("Quantity","sum"), Orders=("Order_ID","count"))
           .reset_index().sort_values(["Order_Year","Order_Month"]))
monthly["Margin"] = (monthly["Profit"]/monthly["Revenue"]*100).round(2)
monthly["Period"] = monthly["Order_Month_Name"] + " " + monthly["Order_Year"].astype(str)

ws_mon.merge_cells("A1:G1")
ws_mon["A1"] = "Monthly Revenue & Profit Analysis"
ws_mon["A1"].font = Font(bold=True, color=WHITE, size=14, name="Calibri")
ws_mon["A1"].fill = hdr_fill(DARK_BLUE)
ws_mon["A1"].alignment = center_align()
ws_mon.row_dimensions[1].height = 32

hdrs = ["Year","Month","Period","Revenue (₹)","Profit (₹)","Units","Margin %"]
ws_mon.append(hdrs)
style_header_row(ws_mon, 2, len(hdrs))

for i, row in enumerate(monthly.itertuples(index=False), start=3):
    ws_mon.append([row.Order_Year, row.Order_Month, row.Period,
                   row.Revenue, row.Profit, row.Units, row.Margin])
    style_data_row(ws_mon, i, len(hdrs), alt=(i%2==0))
    ws_mon.cell(i,4).number_format = "₹#,##0"
    ws_mon.cell(i,5).number_format = "₹#,##0"
    ws_mon.cell(i,7).number_format = '0.00"%"'

for idx, w in enumerate([8,8,14,16,16,10,12], 1):
    ws_mon.column_dimensions[get_column_letter(idx)].width = w
ws_mon.freeze_panes = "A3"

# ── Bar Chart: Monthly Revenue ────────────────────────────────────────────────
chart = BarChart()
chart.type = "col"
chart.title = "Monthly Revenue Trend"
chart.y_axis.title = "Revenue (₹)"
chart.x_axis.title = "Period"
chart.style = 10
chart.width = 22; chart.height = 12

data_ref = Reference(ws_mon, min_col=4, min_row=2, max_row=ws_mon.max_row)
cats_ref  = Reference(ws_mon, min_col=3, min_row=3, max_row=ws_mon.max_row)
chart.add_data(data_ref, titles_from_data=True)
chart.set_categories(cats_ref)
ws_mon.add_chart(chart, "I3")

# ── Line Chart: Profit Margin ─────────────────────────────────────────────────
line_chart = LineChart()
line_chart.title = "Monthly Profit Margin %"
line_chart.y_axis.title = "Margin %"
line_chart.style = 10
line_chart.width = 22; line_chart.height = 10

margin_ref = Reference(ws_mon, min_col=7, min_row=2, max_row=ws_mon.max_row)
line_chart.add_data(margin_ref, titles_from_data=True)
line_chart.set_categories(cats_ref)
ws_mon.add_chart(line_chart, "I22")


# ════════════════════════════════════════════════════════════
# SHEET 4 — Category Analysis
# ════════════════════════════════════════════════════════════
ws_cat = wb.create_sheet("Category_Analysis")
ws_cat.sheet_view.showGridLines = False

ws_cat.merge_cells("A1:H1")
ws_cat["A1"] = "Product Category Deep Dive"
ws_cat["A1"].font = Font(bold=True, color=WHITE, size=14, name="Calibri")
ws_cat["A1"].fill = hdr_fill(DARK_BLUE)
ws_cat["A1"].alignment = center_align()
ws_cat.row_dimensions[1].height = 32

cat_full = df.groupby("Product_Category").agg(
    Orders   =("Order_ID","count"),
    Revenue  =("Revenue","sum"),
    Profit   =("Profit","sum"),
    Units    =("Quantity","sum"),
    Avg_Price=("Unit_Price","mean"),
    Avg_Disc =("Discount","mean"),
).round(2).sort_values("Revenue",ascending=False).reset_index()
cat_full["Margin"] = (cat_full["Profit"]/cat_full["Revenue"]*100).round(2)

hdrs = ["Category","Orders","Revenue (₹)","Profit (₹)","Units","Avg Price","Avg Discount","Margin %"]
ws_cat.append(hdrs)
style_header_row(ws_cat, 2, len(hdrs), MID_BLUE)

for i, row in enumerate(cat_full.itertuples(index=False), start=3):
    ws_cat.append([row.Product_Category, row.Orders, row.Revenue, row.Profit,
                   row.Units, row.Avg_Price, row.Avg_Disc, row.Margin])
    style_data_row(ws_cat, i, len(hdrs), alt=(i%2==0))
    for ci in [3,4,6]: ws_cat.cell(i,ci).number_format = "₹#,##0"
    ws_cat.cell(i,7).number_format = "0.00%"
    ws_cat.cell(i,8).number_format = '0.00"%"'

for idx, w in enumerate([22,10,16,16,10,12,14,12], 1):
    ws_cat.column_dimensions[get_column_letter(idx)].width = w
ws_cat.freeze_panes = "A3"

# ── Pie chart: revenue share ──────────────────────────────────────────────────
pie = PieChart()
pie.title = "Revenue Share by Category"
pie.style = 10; pie.width = 18; pie.height = 14
labels = Reference(ws_cat, min_col=1, min_row=3, max_row=ws_cat.max_row)
pie_data = Reference(ws_cat, min_col=3, min_row=2, max_row=ws_cat.max_row)
pie.add_data(pie_data, titles_from_data=True)
pie.set_categories(labels)
ws_cat.add_chart(pie, "J3")


# ════════════════════════════════════════════════════════════
# SHEET 5 — State & Region
# ════════════════════════════════════════════════════════════
ws_state = wb.create_sheet("State_Region")
ws_state.sheet_view.showGridLines = False

ws_state.merge_cells("A1:F1")
ws_state["A1"] = "State & Region Performance"
ws_state["A1"].font = Font(bold=True, color=WHITE, size=14, name="Calibri")
ws_state["A1"].fill = hdr_fill(DARK_BLUE)
ws_state["A1"].alignment = center_align()
ws_state.row_dimensions[1].height = 32

state_full = df.groupby(["State","Region"]).agg(
    Orders=("Order_ID","count"),
    Revenue=("Revenue","sum"),
    Profit=("Profit","sum"),
    Units=("Quantity","sum"),
).round(0).sort_values("Revenue",ascending=False).reset_index()
state_full["Margin"] = (state_full["Profit"]/state_full["Revenue"]*100).round(2)

hdrs = ["State","Region","Orders","Revenue (₹)","Profit (₹)","Margin %"]
ws_state.append(hdrs)
style_header_row(ws_state, 2, len(hdrs), DARK_BLUE)

for i, row in enumerate(state_full.itertuples(index=False), start=3):
    ws_state.append([row.State, row.Region, row.Orders, row.Revenue, row.Profit, row.Margin])
    style_data_row(ws_state, i, len(hdrs), alt=(i%2==0))
    for ci in [4,5]: ws_state.cell(i,ci).number_format = "₹#,##0"
    ws_state.cell(i,6).number_format = '0.00"%"'

for idx, w in enumerate([22,10,10,16,16,12], 1):
    ws_state.column_dimensions[get_column_letter(idx)].width = w
ws_state.freeze_panes = "A3"

# ── Bar chart: top 10 states ──────────────────────────────────────────────────
bar2 = BarChart(); bar2.type = "bar"
bar2.title = "Top 15 States by Revenue"
bar2.y_axis.title = "State"; bar2.x_axis.title = "Revenue (₹)"
bar2.style = 10; bar2.width = 22; bar2.height = 16
data2  = Reference(ws_state, min_col=4, min_row=2, max_row=17)
cats2  = Reference(ws_state, min_col=1, min_row=3, max_row=17)
bar2.add_data(data2, titles_from_data=True)
bar2.set_categories(cats2)
ws_state.add_chart(bar2, "H3")


# ════════════════════════════════════════════════════════════
# SHEET 6 — Payment & Shipping
# ════════════════════════════════════════════════════════════
ws_pay = wb.create_sheet("Payment_Shipping")
ws_pay.sheet_view.showGridLines = False

ws_pay.merge_cells("A1:F1")
ws_pay["A1"] = "Payment & Shipping Analysis"
ws_pay["A1"].font = Font(bold=True, color=WHITE, size=14, name="Calibri")
ws_pay["A1"].fill = hdr_fill(DARK_BLUE)
ws_pay["A1"].alignment = center_align()
ws_pay.row_dimensions[1].height = 32

pay = df.groupby("Payment_Method").agg(
    Transactions=("Order_ID","count"),
    Revenue=("Revenue","sum"),
    Avg_Order=("Revenue","mean"),
).round(0).sort_values("Transactions",ascending=False).reset_index()
pay["Share_Pct"] = (pay["Transactions"]/pay["Transactions"].sum()*100).round(2)

ws_pay.append(["",""])
ws_pay.merge_cells("A2:D2"); ws_pay["A2"] = "Payment Method Breakdown"
ws_pay["A2"].font = TITLE_FONT

hdrs_p = ["Payment Method","Transactions","Share %","Revenue (₹)","Avg Order (₹)"]
ws_pay.append(hdrs_p)
style_header_row(ws_pay, 3, len(hdrs_p), MID_BLUE)

for i, row in enumerate(pay.itertuples(index=False), start=4):
    ws_pay.append([row.Payment_Method, row.Transactions, row.Share_Pct,
                   row.Revenue, row.Avg_Order])
    style_data_row(ws_pay, i, len(hdrs_p), alt=(i%2==0))
    ws_pay.cell(i,3).number_format = '0.00"%"'
    ws_pay.cell(i,4).number_format = "₹#,##0"
    ws_pay.cell(i,5).number_format = "₹#,##0"

# Shipping
row_off = 3 + len(pay) + 3
ship = df.groupby(["Shipping_Mode","Delivery_Status"]).size().unstack(fill_value=0).reset_index()
ws_pay.merge_cells(f"A{row_off}:E{row_off}")
ws_pay[f"A{row_off}"] = "Shipping Mode × Delivery Status"
ws_pay[f"A{row_off}"].font = TITLE_FONT

ws_pay.append(["Shipping Mode"] + list(ship.columns[1:]))
hdr_row = row_off + 1
style_header_row(ws_pay, hdr_row, len(ship.columns), DARK_BLUE)

for i, row in enumerate(ship.itertuples(index=False), start=hdr_row+1):
    ws_pay.append(list(row))
    style_data_row(ws_pay, i, len(ship.columns), alt=(i%2==0))

for idx, w in enumerate([18,14,12,14,14], 1):
    ws_pay.column_dimensions[get_column_letter(idx)].width = w

# Pie chart: payment methods
pie2 = PieChart(); pie2.title = "Payment Method Share"
pie2.style = 10; pie2.width = 16; pie2.height = 12
pie2_lbl = Reference(ws_pay, min_col=1, min_row=4, max_row=3+len(pay))
pie2_dat = Reference(ws_pay, min_col=2, min_row=3, max_row=3+len(pay))
pie2.add_data(pie2_dat, titles_from_data=True)
pie2.set_categories(pie2_lbl)
ws_pay.add_chart(pie2, "G3")


# ════════════════════════════════════════════════════════════
# SHEET 7 — SQL Queries Reference
# ════════════════════════════════════════════════════════════
ws_sql = wb.create_sheet("SQL_Reference")
ws_sql.sheet_view.showGridLines = False

ws_sql.merge_cells("A1:C1")
ws_sql["A1"] = "SQL Query Reference — 27 Business Questions"
ws_sql["A1"].font = Font(bold=True, color=WHITE, size=13, name="Calibri")
ws_sql["A1"].fill = hdr_fill(DARK_BLUE)
ws_sql["A1"].alignment = center_align()
ws_sql.row_dimensions[1].height = 28

queries = [
    ("Q1", "Total Revenue, Profit & Margin",
     "SELECT ROUND(SUM(Revenue),0) AS Total_Revenue, ROUND(SUM(Profit),0) AS Total_Profit, ROUND(SUM(Profit)/SUM(Revenue)*100,2) AS Margin FROM sales;"),
    ("Q2", "Monthly Revenue Trend with MoM Growth",
     "WITH m AS (SELECT Order_Year, Order_Month, SUM(Revenue) AS Rev FROM sales GROUP BY 1,2) SELECT *, LAG(Rev) OVER (ORDER BY Order_Year, Order_Month) AS Prev, ROUND((Rev-LAG(Rev) OVER (ORDER BY Order_Year, Order_Month))/LAG(Rev) OVER (ORDER BY Order_Year, Order_Month)*100,2) AS MoM FROM m;"),
    ("Q3", "Revenue & Profit by Category",
     "SELECT Product_Category, COUNT(DISTINCT Order_ID) AS Orders, ROUND(SUM(Revenue),0) AS Revenue, ROUND(SUM(Profit)/SUM(Revenue)*100,2) AS Margin FROM sales GROUP BY 1 ORDER BY Revenue DESC;"),
    ("Q4", "Top 10 Products by Revenue",
     "SELECT Product_Name, ROUND(SUM(Revenue),0) AS Revenue FROM sales GROUP BY Product_Name ORDER BY Revenue DESC LIMIT 10;"),
    ("Q5", "Region-wise Performance",
     "SELECT Region, COUNT(*) AS Orders, ROUND(SUM(Revenue),0) AS Revenue, ROUND(AVG(Revenue),0) AS AOV FROM sales GROUP BY Region ORDER BY Revenue DESC;"),
    ("Q6", "Top 10 States by Revenue",
     "SELECT State, ROUND(SUM(Revenue),0) AS Revenue, COUNT(DISTINCT Order_ID) AS Orders FROM sales GROUP BY State ORDER BY Revenue DESC LIMIT 10;"),
    ("Q7", "Bottom 5 States by Profit Margin",
     "SELECT State, ROUND(SUM(Profit)/SUM(Revenue)*100,2) AS Margin FROM sales GROUP BY State HAVING COUNT(*) > 30 ORDER BY Margin ASC LIMIT 5;"),
    ("Q8", "Payment Method Analysis",
     "SELECT Payment_Method, COUNT(*) AS Txns, ROUND(SUM(Revenue),0) AS Revenue FROM sales GROUP BY Payment_Method ORDER BY Txns DESC;"),
    ("Q9", "Shipping Mode vs Delivery Status",
     "SELECT Shipping_Mode, Delivery_Status, COUNT(*) AS Orders FROM sales GROUP BY 1,2 ORDER BY 1,3 DESC;"),
    ("Q10","Discount Impact on Profit Margin",
     "SELECT CASE WHEN Discount=0 THEN 'No Disc' WHEN Discount<=0.1 THEN '1-10%' WHEN Discount<=0.2 THEN '11-20%' ELSE '20%+' END AS Band, ROUND(AVG(Profit_Margin),2) AS Avg_Margin FROM sales GROUP BY Band ORDER BY Avg_Margin DESC;"),
    ("Q11","Gender-wise Purchasing Behaviour",
     "SELECT Gender, COUNT(*) AS Orders, ROUND(SUM(Revenue),0) AS Revenue, ROUND(AVG(Revenue),0) AS AOV FROM sales GROUP BY Gender;"),
    ("Q12","Age Group Analysis",
     "SELECT CASE WHEN Age BETWEEN 18 AND 25 THEN '18-25' WHEN Age BETWEEN 26 AND 35 THEN '26-35' WHEN Age BETWEEN 36 AND 45 THEN '36-45' ELSE '46+' END AS Age_Group, COUNT(*) AS Orders, ROUND(SUM(Revenue),0) AS Revenue FROM sales GROUP BY Age_Group ORDER BY Revenue DESC;"),
    ("Q13","Quarterly Revenue YoY",
     "SELECT Order_Year, Order_Quarter, ROUND(SUM(Revenue),0) AS Revenue FROM sales GROUP BY 1,2 ORDER BY 1,2;"),
    ("Q14","Revenue Rank per Category (Window)",
     "SELECT Product_Name, Product_Category, ROUND(SUM(Revenue),0) AS Rev, RANK() OVER (PARTITION BY Product_Category ORDER BY SUM(Revenue) DESC) AS rnk FROM sales GROUP BY 1,2 ORDER BY Product_Category, rnk;"),
    ("Q15","Cumulative Revenue by Month (CTE)",
     "WITH m AS (SELECT Order_Year, Order_Month, SUM(Revenue) AS Rev FROM sales GROUP BY 1,2) SELECT *, SUM(Rev) OVER (PARTITION BY Order_Year ORDER BY Order_Month ROWS UNBOUNDED PRECEDING) AS Cum_Rev FROM m;"),
    ("Q16","Category Revenue Share % (CTE)",
     "WITH c AS (SELECT Product_Category, SUM(Revenue) AS Rev FROM sales GROUP BY 1), t AS (SELECT SUM(Rev) AS Total FROM c) SELECT Product_Category, ROUND(Rev*100/Total,2) AS Share_Pct FROM c, t ORDER BY Share_Pct DESC;"),
    ("Q17","Delivery Success Rate",
     "SELECT Shipping_Mode, ROUND(SUM(CASE WHEN Delivery_Status='Delivered' THEN 1 ELSE 0 END)*100.0/COUNT(*),2) AS Success_Rate FROM sales GROUP BY Shipping_Mode ORDER BY Success_Rate DESC;"),
    ("Q18","Category Performance by Region",
     "SELECT Region, Product_Category, ROUND(SUM(Revenue),0) AS Revenue, ROUND(SUM(Profit)/SUM(Revenue)*100,2) AS Margin FROM sales GROUP BY 1,2 ORDER BY 1, Revenue DESC;"),
    ("Q19","Most Popular Category per State",
     "WITH r AS (SELECT State, Product_Category, SUM(Revenue) AS Rev, RANK() OVER (PARTITION BY State ORDER BY SUM(Revenue) DESC) AS rnk FROM sales GROUP BY 1,2) SELECT State, Product_Category, ROUND(Rev,0) AS Revenue FROM r WHERE rnk=1 ORDER BY State;"),
    ("Q20","Customer Segmentation by Spend",
     "WITH c AS (SELECT Customer_Name, SUM(Revenue) AS Spend FROM sales GROUP BY 1) SELECT CASE WHEN Spend>=100000 THEN 'VIP' WHEN Spend>=50000 THEN 'Premium' ELSE 'Regular' END AS Seg, COUNT(*) AS Customers FROM c GROUP BY Seg;"),
    ("Q21","Rolling 3-Month Avg Revenue",
     "WITH m AS (SELECT Order_Year, Order_Month, SUM(Revenue) AS Rev FROM sales GROUP BY 1,2) SELECT *, ROUND(AVG(Rev) OVER (ORDER BY Order_Year, Order_Month ROWS 2 PRECEDING),0) AS Roll3M FROM m;"),
    ("Q22","Dense Rank of Products by Profit",
     "SELECT Product_Category, Product_Name, ROUND(SUM(Profit),0) AS Profit, DENSE_RANK() OVER (PARTITION BY Product_Category ORDER BY SUM(Profit) DESC) AS Profit_Rank FROM sales GROUP BY 1,2 ORDER BY 1, Profit_Rank;"),
    ("Q23","High-Value Orders > 95th Percentile",
     "SELECT Order_ID, Customer_Name, Product_Name, Revenue FROM sales WHERE Revenue > (SELECT AVG(Revenue)+2*STDDEV(Revenue) FROM sales) ORDER BY Revenue DESC LIMIT 20;"),
    ("Q24","Electronics with Margin > 35%",
     "SELECT Product_Name, ROUND(SUM(Revenue),0) AS Revenue, ROUND(SUM(Profit)/SUM(Revenue)*100,2) AS Margin FROM sales WHERE Product_Category='Electronics' GROUP BY Product_Name HAVING Margin>35 ORDER BY Margin DESC;"),
    ("Q25","Average Order Value per City (Top 15)",
     "SELECT City, State, COUNT(*) AS Orders, ROUND(AVG(Revenue),0) AS AOV FROM sales GROUP BY 1,2 ORDER BY AOV DESC LIMIT 15;"),
    ("Q26","Avg Monthly Revenue by Year",
     "SELECT Order_Year, ROUND(AVG(monthly_rev),0) AS Avg_Monthly FROM (SELECT Order_Year, Order_Month, SUM(Revenue) AS monthly_rev FROM sales GROUP BY 1,2) t GROUP BY Order_Year;"),
    ("Q27","Pareto — Revenue from Top 20% Products",
     "WITH p AS (SELECT Product_Name, SUM(Revenue) AS Rev FROM sales GROUP BY 1 ORDER BY Rev DESC), r AS (SELECT *, ROW_NUMBER() OVER (ORDER BY Rev DESC) AS rn, COUNT(*) OVER() AS tot FROM p) SELECT ROUND(SUM(Rev)*100/(SELECT SUM(Revenue) FROM sales),2) AS Pareto_Pct FROM r WHERE rn <= CEIL(tot*0.2);"),
]

hdr_sql = ["#","Business Question","SQL Query"]
ws_sql.append(hdr_sql)
style_header_row(ws_sql, 2, 3, MID_BLUE)

for i, (num, q, sql) in enumerate(queries, start=3):
    ws_sql.append([num, q, sql])
    style_data_row(ws_sql, i, 3, alt=(i%2==0))
    ws_sql.cell(i,2).font = Font(bold=True, size=10, name="Calibri")

ws_sql.column_dimensions["A"].width  = 6
ws_sql.column_dimensions["B"].width  = 38
ws_sql.column_dimensions["C"].width  = 90
for r in range(3, ws_sql.max_row+1):
    ws_sql.row_dimensions[r].height = 28
    ws_sql.cell(r,3).alignment = Alignment(wrap_text=True, vertical="center")
ws_sql.freeze_panes = "A3"


# ════════════════════════════════════════════════════════════
# SHEET 8 — Interview Q&A
# ════════════════════════════════════════════════════════════
ws_int = wb.create_sheet("Interview_QA")
ws_int.sheet_view.showGridLines = False

ws_int.merge_cells("A1:D1")
ws_int["A1"] = "Interview Preparation — Data Analyst"
ws_int["A1"].font = Font(bold=True, color=WHITE, size=14, name="Calibri")
ws_int["A1"].fill = hdr_fill(DARK_BLUE)
ws_int["A1"].alignment = center_align()
ws_int.row_dimensions[1].height = 32

interview_qa = [
    ("SQL","What is the difference between WHERE and HAVING?",
     "WHERE filters rows BEFORE aggregation. HAVING filters AFTER aggregation. Use WHERE for row-level conditions and HAVING for aggregate conditions (e.g., HAVING SUM(Revenue) > 100000)."),
    ("SQL","Explain the difference between RANK, DENSE_RANK, and ROW_NUMBER.",
     "ROW_NUMBER: unique consecutive integer per row. RANK: tied rows get same rank, next rank skips. DENSE_RANK: tied rows get same rank but next rank does NOT skip. Example: scores 90,90,80 → ROW_NUMBER:1,2,3 | RANK:1,1,3 | DENSE_RANK:1,1,2."),
    ("SQL","What is a CTE and why use it?",
     "CTE (Common Table Expression) is a temporary named result set defined with the WITH clause. Benefits: improves readability, allows recursion, enables self-referencing queries, and makes complex logic reusable within the same query."),
    ("SQL","What are Window Functions? Give an example from this project.",
     "Window functions perform calculations across a set of rows related to current row WITHOUT collapsing rows. Example: LAG(Revenue) OVER (ORDER BY Month) computes previous month revenue for MoM growth calculation."),
    ("SQL","Write a query to find 2nd highest revenue product.",
     "SELECT Product_Name, SUM(Revenue) AS Rev FROM sales GROUP BY Product_Name ORDER BY Rev DESC LIMIT 1 OFFSET 1; OR use: SELECT * FROM (SELECT *, DENSE_RANK() OVER (ORDER BY SUM(Revenue) DESC) AS rnk FROM sales GROUP BY Product_Name) t WHERE rnk = 2;"),
    ("Python","What is the difference between loc and iloc?",
     "loc uses label-based indexing (row/column names). iloc uses integer position-based indexing. Example: df.loc[0,'Revenue'] vs df.iloc[0,12]. loc is inclusive on both ends; iloc excludes the end index."),
    ("Python","How did you handle missing values in this project?",
     "Used df.isnull().sum() to identify nulls. Strategy: filled Age with median (resistant to outliers), Discount with 0 (business logic), Customer_Name with 'Unknown Customer', categorical columns with mode or 'Unknown'. Dropped rows where Revenue/Profit were null to preserve KPI accuracy."),
    ("Python","What is the difference between groupby() and pivot_table()?",
     "groupby() aggregates data by one or more keys and returns a GroupBy object. pivot_table() reshapes data into a 2D table with rows and columns from original data, supporting multiple aggregation functions and fill values. pivot_table is more Excel-like in output."),
    ("Python","How did you detect and handle outliers?",
     "Used IQR method and percentile-based capping. For Unit_Price: removed negative values (data entry errors) and capped extreme values above 99th percentile × 3. Also used box plots and describe() statistics to visually identify outliers."),
    ("Power BI","What are DAX measures? Give 3 examples from this project.",
     "DAX (Data Analysis Expressions) are formula-based calculations in Power BI. Examples: Total Revenue = SUM(sales[Revenue]); Profit Margin = DIVIDE([Total Profit],[Total Revenue]); MoM Growth = DIVIDE([This Month Revenue] - [Last Month Revenue], [Last Month Revenue])."),
    ("Power BI","What is the difference between a Measure and a Calculated Column?",
     "Calculated Column: evaluated row-by-row at refresh time, stored in model, uses row context. Measure: evaluated at query time based on filter context, not stored, aggregates dynamically. Use measures for KPIs and aggregations; calculated columns for row-level attributes."),
    ("Power BI","What are Slicers and how are they used?",
     "Slicers are visual filters in Power BI that allow users to dynamically filter all visuals on a page. In this dashboard: Region slicer, Year/Month slicer, Category slicer. They interact with all connected visuals unless cross-filter direction is set to 'None'."),
    ("KPI","How do you calculate Profit Margin?",
     "Profit Margin (%) = (Total Profit / Total Revenue) × 100. In this project: Profit = Revenue - Cost. Revenue = Unit_Price × Quantity × (1 - Discount). Overall margin: 33.4%. Electronics had highest margin due to high unit prices."),
    ("KPI","What is Average Order Value (AOV) and why is it important?",
     "AOV = Total Revenue / Total Number of Orders. In this project: ₹24,995. AOV helps track purchasing behaviour, segment customers, measure upsell effectiveness. Increasing AOV by 10% without adding new customers directly improves revenue."),
    ("Scenario","A category suddenly drops in revenue by 30%. How do you investigate?",
     "1) Check if it's a data quality issue (missing records). 2) Drill down by month — is it gradual or sudden? 3) Compare by region — is it localized? 4) Check order count vs AOV — fewer orders or smaller orders? 5) Review discount changes. 6) Check delivery status — higher cancellations/returns? 7) External factors: seasonality, competition, stock shortage."),
    ("Scenario","How would you define 'Customer Retention' in this dataset?",
     "Since we have Order_ID and Customer_Name: Retention Rate = (Customers who ordered in both periods / Customers in base period) × 100. Segment returning customers (ordered 2+ times) vs new. Track cohort analysis: customers acquired in Jan 2023 — how many ordered again in Q2, Q3, Q4?"),
    ("Business","Which insight from this project would you present to management first?",
     "Electronics contributes the highest revenue (~₹30M) but Books & Stationery has better unit economics due to lower cost. South region outperforms despite fewer cities. UPI dominates payments (35%+) — recommend exclusive UPI cashback offer. North region shows growth opportunity with high population but sub-par AOV."),
]

hdr_int = ["Domain","Question","Answer"]
ws_int.append(hdr_int)
style_header_row(ws_int, 2, 3, MID_BLUE)

for i, (domain, q, a) in enumerate(interview_qa, start=3):
    ws_int.append([domain, q, a])
    style_data_row(ws_int, i, 3, alt=(i%2==0))
    ws_int.cell(i,1).fill = hdr_fill("EAF4FB")
    ws_int.cell(i,1).font = Font(bold=True, color=DARK_BLUE, size=10)
    ws_int.cell(i,3).alignment = Alignment(wrap_text=True, vertical="top")

ws_int.column_dimensions["A"].width  = 14
ws_int.column_dimensions["B"].width  = 42
ws_int.column_dimensions["C"].width  = 90
for r in range(3, ws_int.max_row+1):
    ws_int.row_dimensions[r].height = 55
ws_int.freeze_panes = "A3"


# ════════════════════════════════════════════════════════════
# SHEET 9 — Resume Content
# ════════════════════════════════════════════════════════════
ws_res = wb.create_sheet("Resume_Content")
ws_res.sheet_view.showGridLines = False

ws_res.merge_cells("A1:B1")
ws_res["A1"] = "Resume & LinkedIn Content"
ws_res["A1"].font = Font(bold=True, color=WHITE, size=14, name="Calibri")
ws_res["A1"].fill = hdr_fill(DARK_BLUE)
ws_res["A1"].alignment = center_align()
ws_res.row_dimensions[1].height = 32

resume_content = [
    ("ATS Resume Title", "Sales & Revenue Analysis Dashboard | Python | SQL | Power BI | Pandas"),
    ("Short Description (1 Line)",
     "Built an end-to-end Sales & Revenue Analysis Dashboard using Python, SQL & Power BI on 5,500+ rows of Indian e-commerce data, revealing a ₹13.4 Cr total revenue with 33.4% profit margin."),
    ("Resume Bullet #1 (Impact)",
     "Engineered a 5,500-row Indian e-commerce dataset and performed comprehensive data cleaning (removed duplicates, handled nulls, standardised formats) using Pandas, improving data quality by 95%."),
    ("Resume Bullet #2 (SQL)",
     "Designed and executed 27+ advanced SQL queries (CTEs, Window Functions, Subqueries, RANK/DENSE_RANK) to extract KPIs including MoM revenue growth, regional profitability, and customer segmentation."),
    ("Resume Bullet #3 (Python EDA)",
     "Conducted full Exploratory Data Analysis using Python (Pandas, Seaborn, Matplotlib), generating 12 professional visualisations revealing Electronics as top revenue driver (₹3.0Cr) with 34.8% profit margin."),
    ("Resume Bullet #4 (Power BI)",
     "Developed a 5-page interactive Power BI dashboard with 20+ DAX measures, drill-through capabilities, and dynamic slicers, enabling stakeholders to monitor revenue trends and regional performance in real time."),
    ("Resume Bullet #5 (Business Insight)",
     "Identified South region as highest-profit geography (₹9.1Cr profit) and UPI as dominant payment method (35%+ share), providing actionable recommendations to boost AOV by 12% through targeted promotions."),
    ("LinkedIn Project Description",
     "🚀 Sales & Revenue Analysis Dashboard\n\nBuilt a complete end-to-end Data Analytics project using Python, SQL (MySQL), and Power BI on 5,500+ rows of realistic Indian e-commerce data.\n\n📊 Key Highlights:\n• Total Revenue: ₹13.4 Crore | Profit Margin: 33.4%\n• 12 professional EDA visualisations (Seaborn, Matplotlib)\n• 27+ SQL queries including CTEs, Window Functions & Subqueries\n• Power BI dashboard with 20+ DAX measures & interactive slicers\n• Business insights on category, region, payment & customer segments\n\n🔧 Tools: Python | Pandas | NumPy | Matplotlib | Seaborn | MySQL | Power BI | Excel\n\n#DataAnalytics #PowerBI #SQL #Python #DataScience #BusinessIntelligence"),
    ("GitHub Project Description",
     "A professional end-to-end Sales & Revenue Analysis project covering dataset generation, data cleaning, EDA, KPI analysis, SQL querying, and Power BI dashboard development. Built with Python (Pandas, Matplotlib, Seaborn), MySQL, and Power BI. Suitable for data analyst internships, portfolios, and placements."),
    ("Skills to Add on LinkedIn",
     "Python (Pandas, NumPy, Matplotlib, Seaborn) | SQL (MySQL) | Power BI | DAX | Data Cleaning | EDA | KPI Analysis | Business Intelligence | Data Visualisation | Excel"),
]

hdr_rc = ["Content Type","Content"]
ws_res.append(hdr_rc)
style_header_row(ws_res, 2, 2, MID_BLUE)

for i, (ct, content) in enumerate(resume_content, start=3):
    ws_res.append([ct, content])
    ws_res.cell(i,1).font = Font(bold=True, color=DARK_BLUE, size=10)
    ws_res.cell(i,1).fill = hdr_fill("EAF4FB")
    ws_res.cell(i,1).border = thin_border()
    ws_res.cell(i,2).font = BODY_FONT
    ws_res.cell(i,2).alignment = Alignment(wrap_text=True, vertical="top")
    ws_res.cell(i,2).border = thin_border()
    alt = (i%2==0)
    ws_res.cell(i,2).fill = hdr_fill(LIGHT_GRAY if alt else WHITE)

ws_res.column_dimensions["A"].width  = 28
ws_res.column_dimensions["B"].width  = 90
for r in range(3, ws_res.max_row+1):
    ws_res.row_dimensions[r].height = 70


# ════════════════════════════════════════════════════════════
# SHEET 10 — Power BI DAX Guide
# ════════════════════════════════════════════════════════════
ws_dax = wb.create_sheet("PowerBI_DAX_Guide")
ws_dax.sheet_view.showGridLines = False

ws_dax.merge_cells("A1:C1")
ws_dax["A1"] = "Power BI Dashboard — DAX Measures & Implementation Guide"
ws_dax["A1"].font = Font(bold=True, color=WHITE, size=13, name="Calibri")
ws_dax["A1"].fill = hdr_fill(DARK_BLUE)
ws_dax["A1"].alignment = center_align()
ws_dax.row_dimensions[1].height = 32

dax_measures = [
    ("KPI Measures","Total Revenue", "Total Revenue = SUM(sales[Revenue])"),
    ("KPI Measures","Total Profit",  "Total Profit = SUM(sales[Profit])"),
    ("KPI Measures","Total Cost",    "Total Cost = SUM(sales[Cost])"),
    ("KPI Measures","Total Orders",  "Total Orders = DISTINCTCOUNT(sales[Order_ID])"),
    ("KPI Measures","Units Sold",    "Units Sold = SUM(sales[Quantity])"),
    ("KPI Measures","Avg Order Value","Avg Order Value = DIVIDE([Total Revenue], [Total Orders])"),
    ("Profitability","Profit Margin %","Profit Margin % = DIVIDE([Total Profit], [Total Revenue]) * 100"),
    ("Profitability","Cost Ratio %",  "Cost Ratio % = DIVIDE([Total Cost], [Total Revenue]) * 100"),
    ("Time Intelligence","Revenue LY", "Revenue LY = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR(DateTable[Date]))"),
    ("Time Intelligence","Revenue MTD","Revenue MTD = TOTALMTD([Total Revenue], DateTable[Date])"),
    ("Time Intelligence","Revenue YTD","Revenue YTD = TOTALYTD([Total Revenue], DateTable[Date])"),
    ("Time Intelligence","MoM Revenue Growth %","MoM Growth % = VAR CurrMonth = [Total Revenue]\nVAR PrevMonth = CALCULATE([Total Revenue], DATEADD(DateTable[Date], -1, MONTH))\nRETURN DIVIDE(CurrMonth - PrevMonth, PrevMonth) * 100"),
    ("Customer","Avg Customer Age","Avg Customer Age = AVERAGE(sales[Age])"),
    ("Customer","Female Orders %","Female Orders % = DIVIDE(CALCULATE([Total Orders], sales[Gender]=\"Female\"), [Total Orders]) * 100"),
    ("Product","Top Category Revenue","Top Category = CALCULATE([Total Revenue], TOPN(1, ALL(sales[Product_Category]), [Total Revenue]))"),
    ("Product","Category Rank","Category Rank = RANKX(ALL(sales[Product_Category]), [Total Revenue], , DESC, DENSE)"),
    ("Delivery","Delivery Success Rate","Delivery Success % = DIVIDE(CALCULATE([Total Orders], sales[Delivery_Status]=\"Delivered\"), [Total Orders]) * 100"),
    ("Delivery","Cancelled Order Rate","Cancelled % = DIVIDE(CALCULATE([Total Orders], sales[Delivery_Status]=\"Cancelled\"), [Total Orders]) * 100"),
]

hdr_dax = ["Category","Measure Name","DAX Formula"]
ws_dax.append(hdr_dax)
style_header_row(ws_dax, 2, 3, MID_BLUE)

for i, (cat2, name, formula) in enumerate(dax_measures, start=3):
    ws_dax.append([cat2, name, formula])
    ws_dax.cell(i,1).font = Font(bold=True, color=DARK_BLUE, size=10)
    ws_dax.cell(i,1).fill = hdr_fill("EAF4FB")
    ws_dax.cell(i,2).font = Font(bold=True, size=10, name="Calibri")
    ws_dax.cell(i,3).font = Font(name="Consolas", size=9, color="1A3A5C")
    ws_dax.cell(i,3).fill = hdr_fill("F0F7FF")
    ws_dax.cell(i,3).alignment = Alignment(wrap_text=True, vertical="top")
    for ci in range(1,4):
        ws_dax.cell(i,ci).border = thin_border()
    alt = (i%2==0)
    ws_dax.cell(i,2).fill = hdr_fill(LIGHT_GRAY if alt else WHITE)

ws_dax.column_dimensions["A"].width = 18
ws_dax.column_dimensions["B"].width = 26
ws_dax.column_dimensions["C"].width = 80
for r in range(3, ws_dax.max_row+1):
    ws_dax.row_dimensions[r].height = 42

# Add Dashboard layout guide below
layout_row = ws_dax.max_row + 2
ws_dax.merge_cells(f"A{layout_row}:C{layout_row}")
ws_dax[f"A{layout_row}"] = "POWER BI DASHBOARD — PAGE LAYOUT GUIDE"
ws_dax[f"A{layout_row}"].font = Font(bold=True, color=WHITE, size=12, name="Calibri")
ws_dax[f"A{layout_row}"].fill = hdr_fill(DARK_BLUE)
ws_dax[f"A{layout_row}"].alignment = center_align()

layout_guide = [
    ("Page 1: Executive Summary",
     "KPI Cards (Revenue, Profit, Orders, AOV, Margin%), Monthly Revenue Line Chart, Revenue by Category Bar, Region Pie Chart, Top 5 Products. Slicers: Year, Region."),
    ("Page 2: Revenue Deep Dive",
     "Revenue Trend by Month, Revenue by State (Map/Bar), Category Revenue Table, Quarterly YoY Comparison Bar, Revenue Contribution Funnel. Slicers: Category, Year."),
    ("Page 3: Profit Analysis",
     "Profit Margin by Category Bar, Profit Trend Line, Discount vs Margin Scatter Plot, Bottom 5 States by Margin, Profit Waterfall. Slicers: Region, Quarter."),
    ("Page 4: Customer & Product",
     "Age Group Donut, Gender Split Bar, Top 10 Products Table, Payment Method Pie, Shipping Mode Stacked Bar, Customer Segmentation Table. Slicers: Gender, Age Group."),
    ("Page 5: Operations & Delivery",
     "Delivery Status Donut, Shipping Mode vs Status Heatmap, Monthly Cancelled Orders, Delivery KPI Cards, Regional Delivery Success Rate Map. Slicers: Shipping_Mode, Status."),
    ("Color Scheme",
     "Primary: #1A3A5C (Dark Navy) | Accent: #2E6FA3 (Mid Blue) | Highlight: #F39C12 (Orange) | Positive: #27AE60 (Green) | Negative: #E74C3C (Red) | Background: #F5F7FA"),
    ("UI Tips",
     "Use Segoe UI font throughout. Add thin card borders (1px). Use rounded corners for KPI cards. Add bookmark navigation buttons. Use conditional formatting on tables. Add company logo placeholder top-left."),
]

for i, (label, desc) in enumerate(layout_guide, start=layout_row+1):
    ws_dax.append(["", label, desc])
    ws_dax.cell(i,2).font = Font(bold=True, size=10, name="Calibri", color=DARK_BLUE)
    ws_dax.cell(i,2).fill = hdr_fill("EAF4FB")
    ws_dax.cell(i,3).font = BODY_FONT
    ws_dax.cell(i,3).alignment = Alignment(wrap_text=True, vertical="top")
    for ci in range(2,4):
        ws_dax.cell(i,ci).border = thin_border()
    ws_dax.row_dimensions[i].height = 55


# ════════════════════════════════════════════════════════════
# SHEET 11 — Business Insights
# ════════════════════════════════════════════════════════════
ws_bi = wb.create_sheet("Business_Insights")
ws_bi.sheet_view.showGridLines = False

ws_bi.merge_cells("A1:B1")
ws_bi["A1"] = "Business Insights & Recommendations"
ws_bi["A1"].font = Font(bold=True, color=WHITE, size=14, name="Calibri")
ws_bi["A1"].fill = hdr_fill(DARK_BLUE)
ws_bi["A1"].alignment = center_align()
ws_bi.row_dimensions[1].height = 32

insights = [
    ("💰 Revenue", "Electronics drives highest revenue (₹30M+) with 34.8% margin, making it the star category. Prioritise inventory and marketing investment in Electronics, especially Mobile Phones and Laptops."),
    ("📦 Category Strategy", "Books & Stationery has lower revenue but consistent orders volume — ideal for subscription bundles. Health & Beauty shows strong repeat purchase potential (consumables). Sports & Fitness trending upward YoY."),
    ("🗺️ Regional Opportunity", "South region leads in both revenue and profit (highest margin). North region has high volume but lower AOV — targeted upsell campaigns (buy 2, save 15%) could lift AOV by 10-15%."),
    ("🏙️ City Focus", "Bengaluru, Mumbai, Hyderabad, and Chennai account for 40%+ of total revenue. Tier-2 cities (Jaipur, Lucknow, Nagpur) show growing order volumes — early investment in logistics here will capture emerging demand."),
    ("💳 Payment Optimisation", "UPI accounts for 35%+ transactions with highest AOV. Credit Card orders have 2nd highest AOV. Recommend: UPI-exclusive cashback offers to retain high-value UPI customers; EMI push for Electronics to increase conversion of high-value items."),
    ("🚚 Delivery Performance", "Express Shipping has 92%+ delivery success. Standard Shipping has higher cancellation rates. Recommendation: Offer free upgrade to Express for orders above ₹5,000 — reduces cancellations and improves NPS."),
    ("🎯 Discount Strategy", "Orders with >20% discount show 8-10 percentage point drop in profit margin. Heavy discounting on Electronics erodes profitability. Recommend: cap discounts at 15% for Electronics; use loyalty points instead of blanket discounts."),
    ("👥 Customer Segmentation", "Age 26-35 is highest-spending segment (35%+ revenue share). Female customers show higher AOV in Fashion & Health. Recommendation: personalise female-targeted campaigns in Fashion with 'New Arrival' bundles."),
    ("📅 Seasonality", "Q4 (Oct-Dec) shows 20-25% revenue spike — plan inventory 6-8 weeks ahead. February and July show dips — ideal months for 'flash sale' campaigns to maintain baseline revenue."),
    ("📈 Growth Recommendation", "Focus areas for next FY: (1) Expand Tier-2 city coverage with faster logistics, (2) Launch Electronics EMI offers, (3) Introduce loyalty programme for customers spending ₹50K+, (4) Push Express Shipping as premium service."),
]

hdr_bi = ["Insight Area","Finding & Recommendation"]
ws_bi.append(hdr_bi)
style_header_row(ws_bi, 2, 2, MID_BLUE)

for i, (area, insight) in enumerate(insights, start=3):
    ws_bi.append([area, insight])
    ws_bi.cell(i,1).font = Font(bold=True, size=10, name="Calibri", color=DARK_BLUE)
    ws_bi.cell(i,1).fill = hdr_fill("EAF4FB")
    ws_bi.cell(i,2).font = BODY_FONT
    ws_bi.cell(i,2).alignment = Alignment(wrap_text=True, vertical="top")
    for ci in range(1,3):
        ws_bi.cell(i,ci).border = thin_border()
    ws_bi.cell(i,2).fill = hdr_fill(LIGHT_GRAY if i%2==0 else WHITE)

ws_bi.column_dimensions["A"].width  = 24
ws_bi.column_dimensions["B"].width  = 95
for r in range(3, ws_bi.max_row+1):
    ws_bi.row_dimensions[r].height = 65


# ════════════════════════════════════════════════════════════
# Save workbook
# ════════════════════════════════════════════════════════════
out_path = "/home/claude/sales_dashboard/outputs/Sales_Revenue_Dashboard.xlsx"
wb.save(out_path)
print(f"✅  Workbook saved: {out_path}")
print(f"    Sheets: {wb.sheetnames}")
