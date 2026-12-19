-- Use HAVING to filter totals without a separate query.
SELECT customer,
       SUM(amount) AS total
FROM sales
GROUP BY customer
HAVING SUM(amount) > 150
ORDER BY customer;
