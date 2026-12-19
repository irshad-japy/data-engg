-- Sum orders by customer first. Compare the combined spend with 150.
WITH totals AS
  (SELECT customer,
          SUM(amount) AS total
   FROM sales
   GROUP BY customer)
SELECT *
FROM totals
WHERE total > 150
ORDER BY customer;
