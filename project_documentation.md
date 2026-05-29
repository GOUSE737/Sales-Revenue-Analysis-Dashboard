# Sales & Revenue Analysis Dashboard — Project Documentation

**Version:** 1.0  
**Date:** 2024  
**Author:** [Your Name]  
**Tools:** Python | MySQL | Power BI | Excel

---

## 1. Project Overview

This project delivers a complete end-to-end **Sales & Revenue Analysis Dashboard** for a fictional Indian e-commerce company. It demonstrates the full data analyst workflow — from raw dataset creation through to executive-level business insights — using industry-standard tools and professional best practices.

The project is designed to reflect a real company analytics project and is suitable for:
- Data analyst internship portfolios
- Resume and LinkedIn showcasing
- College major/capstone projects
- Interview preparation (SQL, Python, Power BI, Business Analysis)

---

## 2. Problem Statement

An Indian e-commerce company sells products across 6 categories and 15 states. The management team lacks visibility into:
- Which product categories and regions drive the most revenue and profit
- How monthly and quarterly revenue is trending
- Which customer segments generate the highest order value
- How discount policies affect profitability
- Which delivery and shipping modes perform best

**Goal:** Build a comprehensive analytics solution that transforms raw transactional data into actionable business intelligence.

---

## 3. Objectives

1. Generate a realistic, analysis-ready dataset with intentional quality issues
2. Perform complete data cleaning and standardisation
3. Conduct Exploratory Data Analysis (EDA) with professional visualisations
4. Calculate key business KPIs
5. Answer 27 business questions using advanced SQL
6. Design an interactive Power BI dashboard
7. Derive actionable business insights and recommendations
8. Package the project for portfolio and interview use

---

## 4. Dataset Description

### 4.1 Source
Synthetically generated using Python (Faker-style logic), designed to mirror real Indian e-commerce patterns.

### 4.2 Raw Dataset Statistics
| Attribute | Value |
|---|---|
| Total Rows | 5,580 |
| Total Columns | 19 |
| Date Range | Jan 2023 – Dec 2024 |
| States | 15 Indian states |
| Product Categories | 6 |
| Unique Products | 65+ |

### 4.3 Column Descriptions
| Column | Type | Description |
|---|---|---|
| Order_ID | String | Unique order identifier (ORD-XXXXX) |
| Order_Date | Date | Order placement date |
| Customer_Name | String | Realistic Indian full name |
| Gender | Categorical | Male / Female |
| Age | Integer | Customer age (18–65) |
| State | String | Indian state name |
| City | String | City within state |
| Region | Categorical | North / South / East / West / Central |
| Product_Category | Categorical | 6 categories |
| Product_Name | String | Specific product name |
| Quantity | Integer | Units ordered (1–5) |
| Unit_Price | Float | Price per unit (INR) |
| Revenue | Float | Unit_Price × Qty × (1 − Discount) |
| Cost | Float | Cost of goods |
| Profit | Float | Revenue − Cost |
| Discount | Float | Discount rate (0.0 – 0.30) |
| Payment_Method | Categorical | UPI, Credit Card, etc. |
| Shipping_Mode | Categorical | Standard, Express, Same Day, Economy |
| Delivery_Status | Categorical | Delivered, Pending, Cancelled, Returned |

### 4.4 Intentional Data Quality Issues
| Issue | Type | Count |
|---|---|---|
| Duplicate rows | Exact duplicates | ~80 |
| Missing values | NaN across 6 columns | ~140 each |
| Mixed date formats | YYYY-MM-DD / DD/MM/YYYY | ~4% of rows |
| Inconsistent casing | Gender, Region, Payment_Method | ~3% of rows |
| Negative Unit_Price | Outlier/error | 10 rows |
| Extreme Unit_Price | Outlier (₹999,999) | 5 rows |

---

## 5. Technologies Used

| Tool/Library | Version | Purpose |
|---|---|---|
| Python | 3.10+ | Primary programming language |
| Pandas | 2.x | Data manipulation |
| NumPy | 1.25+ | Numerical operations |
| Matplotlib | 3.7+ | Base visualisation |
| Seaborn | 0.12+ | Statistical visualisation |
| openpyxl | 3.1+ | Excel file generation |
| MySQL | 8.0+ | SQL analysis |
| Power BI Desktop | Latest | Interactive dashboard |
| Microsoft Excel | 365/2021 | Pivot tables, charts |

---

## 6. Data Cleaning Process

### Step 1: Load and Inspect
```python
df = pd.read_csv("raw_sales_data.csv")
df.shape          # (5580, 19)
df.isnull().sum() # 140 nulls in 6 columns
df.duplicated().sum() # 58 duplicates
```

### Step 2: Remove Duplicates
Identified 58 exact duplicate rows using `df.duplicated()` and removed with `drop_duplicates()`.

### Step 3: Standardise Text Columns
Applied `.str.strip().str.title()` to: Gender, Region, Payment_Method, Delivery_Status, Product_Category, State, City. This resolved issues like "male" → "Male", "NORTH" → "North", "upi" → "Upi".

### Step 4: Unified Date Formats
Two date formats co-existed in Order_Date: `YYYY-MM-DD` and `DD/MM/YYYY`. A custom `parse_date()` function attempted both formats and standardised to datetime type. Rows with unparseable dates were dropped.

### Step 5: Outlier Treatment
Unit_Price outliers handled in two ways:
- Removed rows with Unit_Price < 1 (negative values = data entry errors)
- Capped at 99th percentile × 3 (extreme values = system glitches)

### Step 6: Recalculate Derived Metrics
Revenue, Profit, and Profit_Margin were recalculated from source columns to ensure consistency after outlier removal.

### Step 7: Null Imputation Strategy
| Column | Strategy | Rationale |
|---|---|---|
| Age | Median | Robust to outliers; preserves distribution |
| Discount | 0.0 | No discount is the default business state |
| Customer_Name | "Unknown Customer" | Maintain row count; flag for investigation |
| City | "Unknown City" | Same as above |
| Payment_Method | "Unknown" | Prevents category errors in analysis |
| Delivery_Status | "Unknown" | Prevents incorrect delivery KPI |

### Step 8: Add Derived Columns
- `Order_Year`, `Order_Month`, `Order_Month_Name`, `Order_Quarter`
- `Profit_Margin = Profit / Revenue × 100`

### Final Dataset
- **Rows:** 5,349 (after cleaning)
- **Columns:** 24 (19 original + 5 derived)
- **Nulls in critical fields:** 0

---

## 7. Exploratory Data Analysis (EDA)

### 7.1 Summary Statistics
| Metric | Revenue (₹) | Profit (₹) | Unit_Price (₹) |
|---|---|---|---|
| Mean | 25,081 | 8,378 | 18,432 |
| Median | 12,476 | 4,162 | 9,247 |
| Std Dev | 28,934 | 9,645 | 22,189 |
| Min | 99 | −1,243 | 99 |
| Max | 269,999 | 89,999 | 89,999 |

### 7.2 Key EDA Findings

**Revenue Trend:** Monthly revenue follows a seasonal pattern with Q4 (Oct–Dec) peaks of 20-25% above average. February and July show consistent dips — ideal for flash sales.

**Category Analysis:** Electronics contributes the highest absolute revenue (~₹30M) and maintains a 34.8% profit margin. Books & Stationery has the most consistent order frequency (high volume, low AOV).

**Regional Patterns:** South region outperforms all others in both revenue and profit. East region shows growth potential with increasing YoY order volume despite lower current revenue.

**Customer Demographics:** The 26-35 age group accounts for 35%+ of revenue. Female customers show higher AOV in Fashion (+12%) and Health & Beauty (+8%) categories.

**Payment Behaviour:** UPI dominates with 35%+ of transactions. Credit card orders have 15% higher AOV than UPI, suggesting higher-value customers prefer credit. Cash on Delivery declining YoY.

**Discount Analysis:** Strong inverse correlation between discount depth and profit margin. Orders with 20-30% discounts show 10 percentage point lower margin than no-discount orders.

---

## 8. KPI Analysis

### Core KPIs
| KPI | Value | Formula |
|---|---|---|
| Total Revenue | ₹13,41,50,650 | SUM(Revenue) |
| Total Profit | ₹4,47,79,192 | SUM(Profit) |
| Profit Margin | 33.4% | Total Profit / Total Revenue × 100 |
| Total Orders | 5,349 | COUNT(DISTINCT Order_ID) |
| Average Order Value | ₹24,995 | Total Revenue / Total Orders |
| Total Units Sold | 11,894 | SUM(Quantity) |

### Category KPIs
| Category | Revenue | Profit | Margin |
|---|---|---|---|
| Electronics | ₹3.0Cr+ | ₹1.0Cr+ | 34.8% |
| Fashion | ₹2.4Cr+ | ₹0.8Cr+ | 33.2% |
| Home & Kitchen | ₹2.2Cr+ | ₹0.7Cr+ | 32.1% |
| Sports & Fitness | ₹2.0Cr+ | ₹0.7Cr+ | 34.1% |
| Health & Beauty | ₹1.9Cr+ | ₹0.6Cr+ | 33.8% |
| Books & Stationery | ₹1.5Cr+ | ₹0.5Cr+ | 33.7% |

---

## 9. SQL Analysis

### Query Coverage
| Level | Concepts Used | Count |
|---|---|---|
| Beginner | SELECT, WHERE, GROUP BY, ORDER BY, LIMIT | 8 |
| Intermediate | HAVING, CASE WHEN, Subqueries, Date Functions | 9 |
| Advanced | CTEs, Window Functions, LAG, RANK, DENSE_RANK, Cumulative SUM | 10 |

### Highlights
- **Q2**: Month-over-Month growth using `LAG()` window function
- **Q14**: Product ranking within category using `RANK() OVER (PARTITION BY)`
- **Q15**: Cumulative revenue using `SUM() OVER (ROWS UNBOUNDED PRECEDING)`
- **Q21**: Most popular category per state using `RANK() + CTE`
- **Q27**: Pareto principle — top 20% products contributing to total revenue

---

## 10. Power BI Dashboard

### Architecture
- **Data Source:** cleaned_sales_data.csv
- **Date Table:** Auto-generated using CALENDARAUTO()
- **Relationships:** sales[Order_Date] → DateTable[Date]
- **Pages:** 5 interactive pages

### DAX Measures (18 total)
Key measures implemented:
- `Total Revenue = SUM(sales[Revenue])`
- `Profit Margin % = DIVIDE([Total Profit], [Total Revenue]) * 100`
- `MoM Growth % = DIVIDE([This Month] - [Last Month], [Last Month]) * 100`
- `Revenue YTD = TOTALYTD([Total Revenue], DateTable[Date])`
- `Delivery Success % = DIVIDE(CALCULATE([Total Orders], Delivered), [Total Orders])`

### Design Principles
- Corporate colour palette: Dark Navy (#1A3A5C), Mid Blue (#2E6FA3), Orange (#F39C12)
- Consistent font: Segoe UI throughout
- White/light grey background for clean readability
- Bookmark navigation between pages
- Cross-filter interactions enabled between all visuals

---

## 11. Business Insights & Recommendations

### Insight 1: Electronics — Invest & Protect
Electronics drives highest revenue with strong margins. Recommendation: introduce EMI payment options for products above ₹20,000 to reduce purchase barrier and increase conversion rate by an estimated 15-20%.

### Insight 2: Discount Policy Reform
Discounts above 20% erode margin by ~10 percentage points. Recommendation: cap Electronics discounts at 15%; replace deep discounts with loyalty point rewards to maintain customer satisfaction without margin sacrifice.

### Insight 3: Regional Expansion
South region performance suggests the market dynamics (urban density, digital payment adoption) favour this business model. Recommendation: prioritise North region with higher population density using targeted AOV-boosting campaigns.

### Insight 4: Payment Method Strategy
UPI's dominance (35%+) aligns with India's digital payment trends. Recommendation: negotiate cashback partnerships with UPI platforms (PhonePe, GPay) for exclusive offers — estimated to increase repeat purchase rate by 8-12%.

### Insight 5: Logistics Improvement
Express Shipping's 92% delivery success vs Standard's ~78% justifies a premium service push. Recommendation: offer complimentary Express upgrade for orders above ₹5,000 — reduces returns/cancellations and improves NPS score.

---

## 12. Challenges Faced

| Challenge | Solution |
|---|---|
| Mixed date formats in raw data | Built a multi-format parser with try/except for both formats |
| Inconsistent text casing | Applied uniform `.str.title()` normalisation pipeline |
| Recalculating Revenue after outlier removal | Separated source columns from derived columns; always derive last |
| Negative profit on some orders | Identified as discount > cost ratio; kept as legitimate business data (loss leaders) |
| Creating visually rich Excel without a BI tool | Used openpyxl with full cell styling, colour-coded KPI cards, and embedded charts |

---

## 13. Future Enhancements

1. **Predictive Analytics**: ARIMA/Prophet forecasting model for monthly revenue projection
2. **Customer Cohort Analysis**: Track retention by acquisition month
3. **A/B Test Framework**: Statistical analysis of discount strategy effectiveness
4. **Streamlit Dashboard**: Convert Python EDA into an interactive web app
5. **Real-time Pipeline**: Apache Kafka + Airflow for live data ingestion
6. **NLP Product Reviews**: Sentiment analysis to link product reviews with return rates
7. **Geo-spatial Visualisation**: Folium/Plotly maps for state-wise heatmaps

---

## 14. Conclusion

This project demonstrates end-to-end proficiency in the data analyst toolkit — from data engineering and statistical analysis to SQL mastery and dashboard design. The insights generated provide concrete, actionable recommendations that a real business could implement.

Key takeaways:
- **Data cleaning is 40% of the analyst's time** — structured cleaning pipelines pay dividends
- **SQL window functions** are essential for time-series and ranking business questions
- **Visualisation clarity** matters more than chart variety — each chart must answer a specific business question
- **Business context** transforms metrics into insights — numbers alone don't make recommendations

---

*Documentation prepared for portfolio, internship, and placement purposes.*
