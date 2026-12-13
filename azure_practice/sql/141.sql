SELECT product,ROUND(100.0*SUM(amount)/(SELECT SUM(amount) FROM sales),2) AS pct FROM sales GROUP BY product ORDER BY product;
