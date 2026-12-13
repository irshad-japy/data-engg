SELECT customer,product,SUM(amount) AS total FROM sales GROUP BY customer,product ORDER BY customer,product;
