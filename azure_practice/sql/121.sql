SELECT c.customer,p.product FROM customers c CROSS JOIN (SELECT DISTINCT product FROM sales) p ORDER BY 1,2;
