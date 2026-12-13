WITH totals AS (SELECT customer,SUM(amount) AS total FROM sales GROUP BY customer) SELECT * FROM totals WHERE total>150 ORDER BY customer;
