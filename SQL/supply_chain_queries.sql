-- Supply Chain Analytics SQL Queries

-- 1. Total Units Sold by Category
SELECT
Category,
SUM(`Units Sold`) AS Total_Units_Sold
FROM inventory_data
GROUP BY Category
ORDER BY Total_Units_Sold DESC;

-- 2. Region-wise Sales Performance
SELECT
Region,
SUM(`Units Sold`) AS Total_Sales
FROM inventory_data
GROUP BY Region
ORDER BY Total_Sales DESC;

-- 3. Top Demand Products
SELECT
`Product ID`,
Category,
AVG(`Demand Forecast`) AS Avg_Demand
FROM inventory_data
GROUP BY `Product ID`, Category
ORDER BY Avg_Demand DESC
LIMIT 10;

-- 4. Low Inventory Products
SELECT
`Product ID`,
Category,
`Inventory Level`,
`Demand Forecast`
FROM inventory_data
WHERE `Inventory Level` < `Demand Forecast`
LIMIT 10;

-- 5. Highest Inventory Gaps
SELECT
`Product ID`,
Category,
`Inventory Level`,
`Demand Forecast`,
ROUND(`Demand Forecast` - `Inventory Level`,2) AS Stock_Gap
FROM inventory_data
WHERE `Inventory Level` < `Demand Forecast`
ORDER BY Stock_Gap DESC
LIMIT 10;

-- 6. Region-wise Average Demand
SELECT
Region,
ROUND(AVG(`Demand Forecast`),2) AS Avg_Demand
FROM inventory_data
GROUP BY Region
ORDER BY Avg_Demand DESC;

-- 7. Total Product Categories
SELECT COUNT(DISTINCT Category) AS Total_Categories
FROM inventory_data;

-- 8. Understock Product Count
SELECT COUNT(*) AS Understock_Count
FROM inventory_data
WHERE `Inventory Level` < `Demand Forecast`;

-- 9. Total Units Sold
SELECT SUM(`Units Sold`) AS Total_Units_Sold
FROM inventory_data;
