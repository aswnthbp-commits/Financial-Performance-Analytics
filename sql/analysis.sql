-- ==========================================
-- FINANCIAL PERFORMANCE ANALYTICS
-- ==========================================

-- Total Sales
SELECT
SUM(Sales) AS Total_Sales
FROM financial_data;

-- Total Profit
SELECT
SUM(Profit) AS Total_Profit
FROM financial_data;

-- Total COGS
SELECT
SUM(COGS) AS Total_COGS
FROM financial_data;

-- Average Sales
SELECT
AVG(Sales) AS Average_Sales
FROM financial_data;

-- Average Profit
SELECT
AVG(Profit) AS Average_Profit
FROM financial_data;

-- Total Units Sold
SELECT
SUM([Units Sold]) AS Total_Units_Sold
FROM financial_data;

-- Sales by Country
SELECT
Country,
SUM(Sales) AS Total_Sales
FROM financial_data
GROUP BY Country
ORDER BY Total_Sales DESC;

-- Profit by Country
SELECT
Country,
SUM(Profit) AS Total_Profit
FROM financial_data
GROUP BY Country
ORDER BY Total_Profit DESC;

-- Sales by Product
SELECT
Product,
SUM(Sales) AS Total_Sales
FROM financial_data
GROUP BY Product
ORDER BY Total_Sales DESC;

-- Profit by Product
SELECT
Product,
SUM(Profit) AS Total_Profit
FROM financial_data
GROUP BY Product
ORDER BY Total_Profit DESC;

-- Sales by Segment
SELECT
Segment,
SUM(Sales) AS Total_Sales
FROM financial_data
GROUP BY Segment
ORDER BY Total_Sales DESC;

-- Profit by Segment
SELECT
Segment,
SUM(Profit) AS Total_Profit
FROM financial_data
GROUP BY Segment
ORDER BY Total_Profit DESC;

-- Sales by Discount Band
SELECT
[Discount Band],
SUM(Sales) AS Total_Sales
FROM financial_data
GROUP BY [Discount Band]
ORDER BY Total_Sales DESC;

-- Monthly Sales
SELECT
[Month Name],
SUM(Sales) AS Total_Sales
FROM financial_data
GROUP BY [Month Name]
ORDER BY MIN([Month Number]);

-- Year-wise Sales
SELECT
Year,
SUM(Sales) AS Total_Sales
FROM financial_data
GROUP BY Year
ORDER BY Year;

-- Year-wise Profit
SELECT
Year,
SUM(Profit) AS Total_Profit
FROM financial_data
GROUP BY Year
ORDER BY Year;

-- Gross Sales by Country
SELECT
Country,
SUM([Gross Sales]) AS Gross_Sales
FROM financial_data
GROUP BY Country
ORDER BY Gross_Sales DESC;

-- Manufacturing Cost by Product
SELECT
Product,
AVG([Manufacturing Price]) AS Manufacturing_Price
FROM financial_data
GROUP BY Product
ORDER BY Manufacturing_Price DESC;

-- Sale Price by Product
SELECT
Product,
AVG([Sale Price]) AS Sale_Price
FROM financial_data
GROUP BY Product
ORDER BY Sale_Price DESC;

-- Profit Margin by Product
SELECT
Product,
ROUND(
(SUM(Profit) * 100.0) /
SUM(Sales),
2
) AS Profit_Margin_Percentage
FROM financial_data
GROUP BY Product
ORDER BY Profit_Margin_Percentage DESC;

-- Top 10 Highest Profit Records
SELECT
Country,
Product,
Segment,
Sales,
Profit
FROM financial_data
ORDER BY Profit DESC
LIMIT 10;

-- Top 10 Highest Sales Records
SELECT
Country,
Product,
Segment,
Sales
FROM financial_data
ORDER BY Sales DESC
LIMIT 10;