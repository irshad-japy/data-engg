SELECT customer FROM customers c WHERE NOT EXISTS (SELECT 1 FROM sales s WHERE s.customer=c.customer);
