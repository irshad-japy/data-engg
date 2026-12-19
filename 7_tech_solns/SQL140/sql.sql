-- Give each product its own amount column. Insert zero for other products before summing by customer.
SELECT customer,
       SUM(CASE
               WHEN product = 'P1' THEN amount
               ELSE 0
           END) AS p1,
       SUM(CASE
               WHEN product = 'P2' THEN amount
               ELSE 0
           END) AS p2
FROM sales
GROUP BY customer
ORDER BY customer;
