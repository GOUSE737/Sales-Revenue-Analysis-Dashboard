# 📊 Sales & Revenue Analysis Dashboard

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQL-MySQL-orange?logo=mysql&logoColor=white" />
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi&logoColor=black" />
  <img src="https://img.shields.io/badge/Excel-Workbook-green?logo=microsoftexcel&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Complete-brightgreen" />
</p>

> A complete end-to-end Data Analytics project covering dataset generation, data cleaning, EDA, KPI analysis, SQL querying, Power BI dashboard design, and business insights — built on 5,500+ rows of realistic Indian e-commerce sales data.

---

## 📌 Project Overview

This project simulates a real-world **Sales & Revenue Analysis** for an Indian e-commerce company. It covers the full data analyst workflow — from raw data to executive-level business insights — making it suitable for internship applications, resume portfolios, and placement preparation.

| Metric | Value |
|---|---|
| 💰 Total Revenue | ₹13.4 Crore |
| 📈 Total Profit | ₹4.5 Crore |
| 📊 Profit Margin | 33.4% |
| 🛒 Total Orders | 5,349 |
| 🛍️ Avg Order Value | ₹24,995 |
| 📦 Total Units Sold | 11,894 |

---

## 🗂️ Project Structure

```
sales-revenue-dashboard/
│
├── data/
│   ├── raw_sales_data.csv          # Generated dataset with dirty data
│   └── cleaned_sales_data.csv      # Final cleaned dataset
│
├── scripts/
│   ├── 01_generate_dataset.py      # Dataset generation (5,500+ rows)
│   ├── 02_data_cleaning.py         # Full data cleaning pipeline
│   ├── 03_eda_kpi.py               # EDA + 12 visualisations + KPI
│   └── 04_build_excel.py           # Excel workbook builder
│
├── sql/
│   └── sales_analysis.sql          # 27 SQL queries (beginner to advanced)
│
├── outputs/
│   ├── Sales_Revenue_Dashboard.xlsx  # 11-sheet Excel workbook
│   ├── 01_monthly_revenue_trend.png
│   ├── 02_revenue_by_category.png
│   ├── 03_profit_margin_category.png
│   ├── 04_region_analysis.png
│   ├── 05_top_products.png
│   ├── 06_payment_methods.png
│   ├── 07_age_distribution.png
│   ├── 08_shipping_heatmap.png
│   ├── 09_discount_impact.png
│   ├── 10_correlation_heatmap.png
│   ├── 11_state_revenue.png
│   ├── 12_quarterly_revenue.png
│   └── kpi_summary.txt
│
└── docs/
    └── project_documentation.md    # Full project documentation
```

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| **Python 3.10+** | Data generation, cleaning, EDA, visualisation |
| **Pandas** | Data manipulation and analysis |
| **NumPy** | Numerical operations |
| **Matplotlib & Seaborn** | Professional data visualisation |
| **MySQL** | SQL analysis (27+ business queries) |
| **Power BI** | Interactive dashboard (DAX measures, slicers) |
| **openpyxl** | Excel workbook creation with charts & styling |
| **Excel** | KPI summary, pivot tables, reference |

---

## 📋 Dataset Description

The dataset contains **5,500+ rows** of realistic Indian e-commerce sales data with the following columns:

| Column | Description |
|---|---|
| Order_ID | Unique order identifier (ORD-10001...) |
| Order_Date | Date of order (2023–2024) |
| Customer_Name | Realistic Indian customer names |
| Gender | Male / Female |
| Age | Customer age (18–65) |
| State / City | Indian states and cities |
| Region | North / South / East / West / Central |
| Product_Category | 6 categories (Electronics, Fashion, etc.) |
| Product_Name | 65+ realistic product names |
| Quantity | Units ordered (1–5) |
| Unit_Price | Product price in INR |
| Revenue | Unit_Price × Quantity × (1 − Discount) |
| Cost | Cost of goods |
| Profit | Revenue − Cost |
| Discount | Discount applied (0–30%) |
| Payment_Method | UPI, Credit Card, Debit Card, etc. |
| Shipping_Mode | Standard, Express, Same Day, Economy |
| Delivery_Status | Delivered, Pending, Cancelled, Returned |

**Intentional data quality issues included:**
- ~80 duplicate rows
- ~140 null values across key columns
- Mixed date formats (YYYY-MM-DD and DD/MM/YYYY)
- Inconsistent text casing (gender, region, payment method)
- Outlier Unit_Price values (negative and extreme)

---

## 🔧 Data Cleaning Steps

1. **Duplicate Removal** — Identified and dropped 58 exact duplicate rows
2. **Date Standardisation** — Unified two date formats into `YYYY-MM-DD`
3. **Text Normalisation** — Applied `.str.title()` to Gender, Region, Payment_Method, etc.
4. **Null Imputation** — Age → median; Discount → 0; Categoricals → "Unknown"
5. **Outlier Treatment** — Removed negative Unit_Price; capped at 99th percentile × 3
6. **Derived Columns** — Added Year, Month, Quarter, Profit_Margin
7. **Consistency Validation** — Recalculated Revenue, Profit from source columns

Final clean dataset: **5,349 rows × 24 columns**, zero nulls in critical fields.

---

## 📊 EDA Visualisations

| # | Chart | Key Finding |
|---|---|---|
| 1 | Monthly Revenue Trend | Q4 spike; seasonal July dip |
| 2 | Revenue by Category | Electronics leads (₹30M+) |
| 3 | Profit Margin by Category | All categories above 30% |
| 4 | Region Revenue + Profit Pie | South region #1 |
| 5 | Top 10 Products | HP Pavilion, iPhone, Dell |
| 6 | Payment Method Distribution | UPI dominates at 35%+ |
| 7 | Customer Age Distribution | Peak 26-35 age group |
| 8 | Shipping × Delivery Heatmap | Express = highest success rate |
| 9 | Discount Impact on Margin | 20%+ discount cuts margin by 10pp |
| 10 | Correlation Heatmap | Revenue ↔ Profit (0.89 corr.) |
| 11 | Top 12 States Revenue | Maharashtra, Delhi, Karnataka top 3 |
| 12 | Quarterly Revenue Bars | Steady YoY growth |

---

## 🗄️ SQL Analysis Highlights

27 business questions answered using MySQL, covering:

- **Basic**: SELECT, GROUP BY, ORDER BY, HAVING, Aggregates
- **Intermediate**: Subqueries, CASE WHEN, JOINS, Date functions
- **Advanced**: CTEs, Window Functions (LAG, RANK, DENSE_RANK, ROW_NUMBER, SUM OVER), Rolling averages, Cumulative revenue, Pareto analysis

Example — Monthly MoM Revenue Growth:
```sql
WITH monthly AS (
    SELECT Order_Year, Order_Month, SUM(Revenue) AS Rev
    FROM sales GROUP BY Order_Year, Order_Month
)
SELECT *,
    LAG(Rev) OVER (ORDER BY Order_Year, Order_Month) AS Prev_Rev,
    ROUND((Rev - LAG(Rev) OVER (ORDER BY Order_Year, Order_Month))
          / LAG(Rev) OVER (ORDER BY Order_Year, Order_Month) * 100, 2) AS MoM_Pct
FROM monthly ORDER BY Order_Year, Order_Month;
```

---

## 📊 Excel Workbook — 11 Sheets

| Sheet | Contents |
|---|---|
| Raw_Data | First 500 rows of raw data (reference) |
| KPI_Dashboard | Colour-coded KPI cards + category/region tables |
| Monthly_Analysis | Month-wise data + bar + line charts |
| Category_Analysis | Deep-dive category table + pie chart |
| State_Region | State/region rankings + bar chart |
| Payment_Shipping | Payment pie + shipping heatmap table |
| SQL_Reference | All 27 SQL queries with descriptions |
| Interview_QA | 17 interview Q&As (SQL, Python, Power BI, Scenario) |
| Resume_Content | ATS resume bullets + LinkedIn description |
| PowerBI_DAX_Guide | 18 DAX measures + 5-page dashboard layout guide |
| Business_Insights | 10 actionable management-level recommendations |

---

## 📈 Power BI Dashboard Pages

**Page 1 — Executive Summary**: KPI cards, monthly revenue trend, category revenue bar, region pie, top 5 products, Year/Region slicers

**Page 2 — Revenue Deep Dive**: Revenue by state (map), category table, quarterly YoY bars

**Page 3 — Profit Analysis**: Margin by category, discount vs margin scatter, profit waterfall

**Page 4 — Customer & Product**: Age group donut, gender split, payment method pie, top 10 products

**Page 5 — Operations**: Delivery status donut, shipping heatmap, cancelled orders trend

---

## 💡 Key Business Insights

1. **Electronics** is the top revenue driver (₹30M+) with a 34.8% profit margin — increase inventory and run EMI promotions
2. **South region** leads profitability; **North region** has volume but lower AOV — upsell opportunity
3. **UPI** is the #1 payment method (35%+ share) with highest AOV — loyalty cashback can drive retention
4. **Discounts above 20%** reduce profit margin by ~10 percentage points — cap discounts at 15% for Electronics
5. **Q4 (Oct-Dec)** generates 20-25% more revenue — plan inventory 6-8 weeks ahead
6. **Express Shipping** has 92%+ delivery success vs ~78% for Standard — consider free Express upgrade above ₹5,000

---

## 🚀 Installation & Usage

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/sales-revenue-dashboard.git
cd sales-revenue-dashboard

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn openpyxl faker

# 3. Generate the dataset
python scripts/01_generate_dataset.py

# 4. Clean the data
python scripts/02_data_cleaning.py

# 5. Run EDA and KPI analysis
python scripts/03_eda_kpi.py

# 6. Build the Excel workbook
python scripts/04_build_excel.py

# 7. For SQL analysis — import cleaned_sales_data.csv into MySQL and run:
# sql/sales_analysis.sql
```

---

## 🔮 Future Enhancements

- [ ] Add customer cohort retention analysis
- [ ] Integrate real-time data via API
- [ ] Build Streamlit web dashboard
- [ ] Add forecasting model (ARIMA / Prophet)
- [ ] Automate pipeline with Apache Airflow
- [ ] Add A/B test analysis for discount strategies
- [ ] Connect Power BI to live MySQL database

---

## 📄 License

This project is for educational and portfolio purposes. Feel free to fork and adapt.

---

## 🙋 Author

**[Your Name]**
- LinkedIn: [linkedin.com/in/yourprofile](https://linkedin.com)
- GitHub: [github.com/yourusername](https://github.com)
- Email: your.email@example.com

---

*⭐ If this project helped you, give it a star on GitHub!*
