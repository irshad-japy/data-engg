-- Count matches per customer in a correlated subquery. Empty matches count as zero.
SELECT c.customer,

  (SELECT COUNT(*)
   FROM sales s
   WHERE s.customer = c.customer) AS orders
FROM customers c
ORDER BY customer;
