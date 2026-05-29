-- ============================================================
--  Sales & Revenue Analysis Dashboard
--  SQL Analysis — MySQL Syntax
--  25+ Business Questions answered with professional queries
-- ============================================================

-- ─── TABLE CREATION ─────────────────────────────────────────
CREATE DATABASE IF NOT EXISTS sales_dashboard;
USE sales_dashboard;

DROP TABLE IF EXISTS sales;
CREATE TABLE sales (
    Order_ID        VARCHAR(20),
    Order_Date      DATE,
    Customer_Name   VARCHAR(100),
    Gender          VARCHAR(10),
    Age             INT,
    State           VARCHAR(60),
    City            VARCHAR(60),
    Region          VARCHAR(20),
    Product_Category VARCHAR(50),
    Product_Name    VARCHAR(100),
    Quantity        INT,
    Unit_Price      DECIMAL(12,2),
    Revenue         DECIMAL(12,2),
    Cost            DECIMAL(12,2),
    Profit          DECIMAL(12,2),
    Discount        DECIMAL(5,4),
    Payment_Method  VARCHAR(30),
    Shipping_Mode   VARCHAR(20),
    Delivery_Status VARCHAR(20),
    Order_Year      INT,
    Order_Month     INT,
    Order_Month_Name VARCHAR(5),
    Order_Quarter   INT,
    Profit_Margin   DECIMAL(6,2)
);

-- LOAD DATA INFILE '/path/to/cleaned_sales_data.csv'
-- INTO TABLE sales  FIELDS TERMINATED BY ',' ...;


-- ════════════════════════════════════════════════════════════
-- Q1. Total Revenue, Total Profit & Overall Profit Margin
-- ════════════════════════════════════════════════════════════
SELECT
    ROUND(SUM(Revenue),0)          AS Total_Revenue,
    ROUND(SUM(Profit),0)           AS Total_Profit,
    ROUND(SUM(Profit)/SUM(Revenue)*100, 2) AS Profit_Margin_Pct
FROM sales;


-- ════════════════════════════════════════════════════════════
-- Q2. Monthly Revenue Trend with Month-over-Month Growth
-- ════════════════════════════════════════════════════════════
WITH monthly AS (
    SELECT
        Order_Year,
        Order_Month,
        ROUND(SUM(Revenue),0) AS Monthly_Revenue
    FROM sales
    GROUP BY Order_Year, Order_Month
)
SELECT
    Order_Year,
    Order_Month,
    Monthly_Revenue,
    LAG(Monthly_Revenue) OVER (ORDER BY Order_Year, Order_Month) AS Prev_Month_Revenue,
    ROUND(
      (Monthly_Revenue - LAG(Monthly_Revenue) OVER (ORDER BY Order_Year, Order_Month))
      / LAG(Monthly_Revenue) OVER (ORDER BY Order_Year, Order_Month) * 100, 2
    ) AS MoM_Growth_Pct
FROM monthly
ORDER BY Order_Year, Order_Month;


-- ════════════════════════════════════════════════════════════
-- Q3. Revenue and Profit by Product Category
-- ════════════════════════════════════════════════════════════
SELECT
    Product_Category,
    COUNT(DISTINCT Order_ID)          AS Total_Orders,
    SUM(Quantity)                     AS Units_Sold,
    ROUND(SUM(Revenue),0)             AS Total_Revenue,
    ROUND(SUM(Profit),0)              AS Total_Profit,
    ROUND(SUM(Profit)/SUM(Revenue)*100,2) AS Profit_Margin
FROM sales
GROUP BY Product_Category
ORDER BY Total_Revenue DESC;


-- ════════════════════════════════════════════════════════════
-- Q4. Top 10 Products by Revenue
-- ════════════════════════════════════════════════════════════
SELECT
    Product_Name,
    Product_Category,
    COUNT(*) AS Orders,
    ROUND(SUM(Revenue),0) AS Total_Revenue,
    ROUND(SUM(Profit),0)  AS Total_Profit
FROM sales
GROUP BY Product_Name, Product_Category
ORDER BY Total_Revenue DESC
LIMIT 10;


-- ════════════════════════════════════════════════════════════
-- Q5. Region-wise Performance
-- ════════════════════════════════════════════════════════════
SELECT
    Region,
    COUNT(DISTINCT Order_ID)    AS Orders,
    ROUND(SUM(Revenue),0)       AS Revenue,
    ROUND(SUM(Profit),0)        AS Profit,
    ROUND(AVG(Revenue),0)       AS Avg_Order_Value,
    ROUND(SUM(Profit)/SUM(Revenue)*100,2) AS Margin_Pct
FROM sales
GROUP BY Region
ORDER BY Revenue DESC;


-- ════════════════════════════════════════════════════════════
-- Q6. Top 10 States by Revenue
-- ════════════════════════════════════════════════════════════
SELECT
    State,
    Region,
    ROUND(SUM(Revenue),0)  AS Total_Revenue,
    ROUND(SUM(Profit),0)   AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Orders
FROM sales
GROUP BY State, Region
ORDER BY Total_Revenue DESC
LIMIT 10;


-- ════════════════════════════════════════════════════════════
-- Q7. Bottom 5 States by Profit Margin (need attention)
-- ════════════════════════════════════════════════════════════
SELECT
    State,
    ROUND(SUM(Revenue),0) AS Revenue,
    ROUND(SUM(Profit),0)  AS Profit,
    ROUND(SUM(Profit)/SUM(Revenue)*100,2) AS Profit_Margin_Pct
FROM sales
GROUP BY State
HAVING COUNT(*) > 30
ORDER BY Profit_Margin_Pct ASC
LIMIT 5;


-- ════════════════════════════════════════════════════════════
-- Q8. Payment Method Analysis
-- ════════════════════════════════════════════════════════════
SELECT
    Payment_Method,
    COUNT(*)              AS Transactions,
    ROUND(COUNT(*)*100.0/(SELECT COUNT(*) FROM sales), 2) AS Share_Pct,
    ROUND(SUM(Revenue),0) AS Total_Revenue,
    ROUND(AVG(Revenue),0) AS Avg_Order_Value
FROM sales
GROUP BY Payment_Method
ORDER BY Transactions DESC;


-- ════════════════════════════════════════════════════════════
-- Q9. Shipping Mode Performance
-- ════════════════════════════════════════════════════════════
SELECT
    Shipping_Mode,
    Delivery_Status,
    COUNT(*) AS Orders,
    ROUND(SUM(Revenue),0) AS Revenue
FROM sales
GROUP BY Shipping_Mode, Delivery_Status
ORDER BY Shipping_Mode, Orders DESC;


-- ════════════════════════════════════════════════════════════
-- Q10. Impact of Discount on Profit Margin
-- ════════════════════════════════════════════════════════════
SELECT
    CASE
        WHEN Discount = 0           THEN 'No Discount'
        WHEN Discount <= 0.10       THEN '1-10%'
        WHEN Discount <= 0.20       THEN '11-20%'
        WHEN Discount <= 0.30       THEN '21-30%'
        ELSE '30%+'
    END AS Discount_Band,
    COUNT(*)                        AS Orders,
    ROUND(AVG(Revenue),0)           AS Avg_Revenue,
    ROUND(AVG(Profit_Margin),2)     AS Avg_Profit_Margin
FROM sales
GROUP BY Discount_Band
ORDER BY Avg_Profit_Margin DESC;


-- ════════════════════════════════════════════════════════════
-- Q11. Gender-wise Purchasing Behaviour
-- ════════════════════════════════════════════════════════════
SELECT
    Gender,
    COUNT(DISTINCT Order_ID)    AS Orders,
    ROUND(SUM(Revenue),0)       AS Revenue,
    ROUND(AVG(Revenue),0)       AS Avg_Order_Value,
    ROUND(AVG(Age),0)           AS Avg_Age
FROM sales
GROUP BY Gender;


-- ════════════════════════════════════════════════════════════
-- Q12. Age Group Analysis
-- ════════════════════════════════════════════════════════════
SELECT
    CASE
        WHEN Age BETWEEN 18 AND 25 THEN '18-25'
        WHEN Age BETWEEN 26 AND 35 THEN '26-35'
        WHEN Age BETWEEN 36 AND 45 THEN '36-45'
        WHEN Age BETWEEN 46 AND 55 THEN '46-55'
        ELSE '56+'
    END AS Age_Group,
    COUNT(*)              AS Orders,
    ROUND(SUM(Revenue),0) AS Revenue,
    ROUND(AVG(Revenue),0) AS Avg_Order_Value
FROM sales
GROUP BY Age_Group
ORDER BY Revenue DESC;


-- ════════════════════════════════════════════════════════════
-- Q13. Quarterly Revenue Comparison (YoY)
-- ════════════════════════════════════════════════════════════
SELECT
    Order_Year,
    Order_Quarter,
    ROUND(SUM(Revenue),0) AS Quarterly_Revenue,
    ROUND(SUM(Profit),0)  AS Quarterly_Profit
FROM sales
GROUP BY Order_Year, Order_Quarter
ORDER BY Order_Year, Order_Quarter;


-- ════════════════════════════════════════════════════════════
-- Q14. Revenue Rank per Category (Window Function)
-- ════════════════════════════════════════════════════════════
SELECT
    Product_Name,
    Product_Category,
    ROUND(SUM(Revenue),0) AS Revenue,
    RANK() OVER (PARTITION BY Product_Category ORDER BY SUM(Revenue) DESC) AS Rank_In_Category
FROM sales
GROUP BY Product_Name, Product_Category
ORDER BY Product_Category, Rank_In_Category;


-- ════════════════════════════════════════════════════════════
-- Q15. Running Cumulative Revenue by Month
-- ════════════════════════════════════════════════════════════
WITH monthly_rev AS (
    SELECT Order_Year, Order_Month, ROUND(SUM(Revenue),0) AS Monthly_Revenue
    FROM sales GROUP BY Order_Year, Order_Month
)
SELECT
    Order_Year,
    Order_Month,
    Monthly_Revenue,
    SUM(Monthly_Revenue) OVER (
        PARTITION BY Order_Year ORDER BY Order_Month
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS Cumulative_Revenue
FROM monthly_rev
ORDER BY Order_Year, Order_Month;


-- ════════════════════════════════════════════════════════════
-- Q16. High-Value Orders (Above 95th Percentile)
-- ════════════════════════════════════════════════════════════
SELECT Order_ID, Customer_Name, Product_Name, Revenue, Profit
FROM sales
WHERE Revenue > (
    SELECT PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY Revenue)
    -- MySQL alternative:
    -- SELECT MAX(Revenue) FROM (SELECT Revenue FROM sales ORDER BY Revenue LIMIT FLOOR(0.95*COUNT(*))) t
)
ORDER BY Revenue DESC
LIMIT 20;


-- ════════════════════════════════════════════════════════════
-- Q17. Category Revenue % Share Using CTE
-- ════════════════════════════════════════════════════════════
WITH cat_revenue AS (
    SELECT Product_Category, ROUND(SUM(Revenue),0) AS Cat_Revenue
    FROM sales GROUP BY Product_Category
),
total AS (SELECT SUM(Cat_Revenue) AS Total_Rev FROM cat_revenue)
SELECT
    c.Product_Category,
    c.Cat_Revenue,
    ROUND(c.Cat_Revenue * 100.0 / t.Total_Rev, 2) AS Revenue_Share_Pct
FROM cat_revenue c, total t
ORDER BY Revenue_Share_Pct DESC;


-- ════════════════════════════════════════════════════════════
-- Q18. Average Order Value per City (Top 15)
-- ════════════════════════════════════════════════════════════
SELECT City, State, COUNT(*) AS Orders, ROUND(AVG(Revenue),0) AS AOV
FROM sales
GROUP BY City, State
ORDER BY AOV DESC
LIMIT 15;


-- ════════════════════════════════════════════════════════════
-- Q19. Delivery Success Rate by Shipping Mode
-- ════════════════════════════════════════════════════════════
SELECT
    Shipping_Mode,
    COUNT(*) AS Total_Orders,
    SUM(CASE WHEN Delivery_Status='Delivered' THEN 1 ELSE 0 END) AS Delivered,
    ROUND(SUM(CASE WHEN Delivery_Status='Delivered' THEN 1 ELSE 0 END)*100.0/COUNT(*),2) AS Success_Rate_Pct
FROM sales
GROUP BY Shipping_Mode
ORDER BY Success_Rate_Pct DESC;


-- ════════════════════════════════════════════════════════════
-- Q20. Category Performance by Region (Cross Analysis)
-- ════════════════════════════════════════════════════════════
SELECT
    Region,
    Product_Category,
    ROUND(SUM(Revenue),0) AS Revenue,
    ROUND(SUM(Profit)/SUM(Revenue)*100,2) AS Margin_Pct
FROM sales
GROUP BY Region, Product_Category
ORDER BY Region, Revenue DESC;


-- ════════════════════════════════════════════════════════════
-- Q21. Most Popular Category per State
-- ════════════════════════════════════════════════════════════
WITH ranked AS (
    SELECT
        State,
        Product_Category,
        SUM(Revenue) AS Revenue,
        RANK() OVER (PARTITION BY State ORDER BY SUM(Revenue) DESC) AS rnk
    FROM sales
    GROUP BY State, Product_Category
)
SELECT State, Product_Category, ROUND(Revenue,0) AS Revenue
FROM ranked WHERE rnk = 1
ORDER BY State;


-- ════════════════════════════════════════════════════════════
-- Q22. Average Monthly Revenue per Year (HAVING clause)
-- ════════════════════════════════════════════════════════════
SELECT
    Order_Year,
    ROUND(AVG(monthly_rev),0) AS Avg_Monthly_Revenue
FROM (
    SELECT Order_Year, Order_Month, SUM(Revenue) AS monthly_rev
    FROM sales
    GROUP BY Order_Year, Order_Month
) t
GROUP BY Order_Year
HAVING Avg_Monthly_Revenue > 0
ORDER BY Order_Year;


-- ════════════════════════════════════════════════════════════
-- Q23. Customer Segmentation by Total Spend
-- ════════════════════════════════════════════════════════════
WITH cust_spend AS (
    SELECT Customer_Name, ROUND(SUM(Revenue),0) AS Total_Spend
    FROM sales GROUP BY Customer_Name
)
SELECT
    CASE
        WHEN Total_Spend >= 100000 THEN 'VIP'
        WHEN Total_Spend >= 50000  THEN 'Premium'
        WHEN Total_Spend >= 20000  THEN 'Regular'
        ELSE 'Occasional'
    END AS Segment,
    COUNT(*) AS Customers,
    ROUND(AVG(Total_Spend),0) AS Avg_Spend,
    ROUND(SUM(Total_Spend),0) AS Total_Revenue
FROM cust_spend
GROUP BY Segment
ORDER BY Total_Revenue DESC;


-- ════════════════════════════════════════════════════════════
-- Q24. Electronics Products with Profit Margin > 35%
-- ════════════════════════════════════════════════════════════
SELECT Product_Name, ROUND(SUM(Revenue),0) AS Revenue,
       ROUND(SUM(Profit)/SUM(Revenue)*100,2) AS Profit_Margin
FROM sales
WHERE Product_Category = 'Electronics'
GROUP BY Product_Name
HAVING Profit_Margin > 35
ORDER BY Profit_Margin DESC;


-- ════════════════════════════════════════════════════════════
-- Q25. Dense Rank of Products by Profit within Category
-- ════════════════════════════════════════════════════════════
SELECT
    Product_Category,
    Product_Name,
    ROUND(SUM(Profit),0) AS Total_Profit,
    DENSE_RANK() OVER (
        PARTITION BY Product_Category ORDER BY SUM(Profit) DESC
    ) AS Profit_Rank
FROM sales
GROUP BY Product_Category, Product_Name
ORDER BY Product_Category, Profit_Rank;


-- ════════════════════════════════════════════════════════════
-- Q26. Rolling 3-Month Average Revenue
-- ════════════════════════════════════════════════════════════
WITH m AS (
    SELECT Order_Year, Order_Month, ROUND(SUM(Revenue),0) AS Rev
    FROM sales GROUP BY Order_Year, Order_Month
)
SELECT
    Order_Year, Order_Month, Rev,
    ROUND(AVG(Rev) OVER (
        ORDER BY Order_Year, Order_Month
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ),0) AS Rolling_3M_Avg
FROM m
ORDER BY Order_Year, Order_Month;


-- ════════════════════════════════════════════════════════════
-- Q27. Revenue Contribution of Top 20% Products (Pareto)
-- ════════════════════════════════════════════════════════════
WITH prod_rev AS (
    SELECT Product_Name, ROUND(SUM(Revenue),0) AS Revenue
    FROM sales GROUP BY Product_Name
    ORDER BY Revenue DESC
),
ranked AS (
    SELECT *,
        ROW_NUMBER() OVER (ORDER BY Revenue DESC) AS rn,
        COUNT(*) OVER () AS total_products
    FROM prod_rev
)
SELECT
    SUM(Revenue) AS Top20_Revenue,
    ROUND(SUM(Revenue)*100/(SELECT SUM(Revenue) FROM sales),2) AS Pct_Of_Total
FROM ranked
WHERE rn <= CEIL(total_products * 0.2);
