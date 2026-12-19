-- Build a distinct product list before pairing every customer with every product.
SELECT c.customer,
       p.product
FROM customers c
CROSS JOIN
  (SELECT DISTINCT product
   FROM sales) p
ORDER BY 1,
         2;
