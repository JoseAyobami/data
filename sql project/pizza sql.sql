-- SELECT SUM(total_price) from pizza_sales
-- select * from pizza_sales


-- 2. Average Order Values: The average amount spent per order, calculated by dividing the total revenue by the amount of orders.
-- SELECT SUM(total_price) / COUNT(DISTINCT order_id) AS Avg_Order_Value FROM pizza_sales

-- 3. Total Pizza Sold: The sum of quantities of all pizza sold
-- SELECT SUM(quantity) AS Total_Pizza_Sold from pizza_sales

-- 4. Total Orders: The total number of orders placed
-- SELECT COUNT(DISTINCT order_id) AS Total_Orders FROM pizza_sales


-- 5. Average Pizza Per Order: The average number of pizza sold per order, calculated by dividing the total number of pizZas sold by number of orders
SELECT SUM(quantity) / COUNT(DISTINCT order_id) from pizza_sales