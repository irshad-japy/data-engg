-- Test whether at least one sale exists. Multiple orders still produce one customer.
SELECT customer
FROM customers c
WHERE EXISTS
    (SELECT 1
     FROM sales s
     WHERE s.customer = c.customer)
ORDER BY customer;
