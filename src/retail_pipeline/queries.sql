SELECT product_name, SUM(quantity) AS total_quantity
FROM retail_sales
GROUP BY product_name
ORDER BY total_quantity DESC
LIMIT 5;

SELECT store_name, sale_date, SUM(total_revenue) AS revenue
FROM retail_sales
GROUP BY store_name, sale_date
ORDER BY revenue DESC;
