-- Keep all customers and count only populated order IDs. Customer C must have zero orders.
SELECT c.customer,
       COUNT(s.id) AS orders
FROM customers c
LEFT JOIN sales s ON c.customer = s.customer
GROUP BY c.customer
ORDER BY c.customer;
