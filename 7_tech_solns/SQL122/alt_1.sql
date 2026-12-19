-- Use membership so multiple sales cannot multiply the customer row.
SELECT customer
FROM customers
WHERE customer IN
    (SELECT customer
     FROM sales)
ORDER BY customer;
