-- Each customer and product pair gets a separate subtotal.
SELECT customer,
       product,
       SUM(amount) AS total
FROM sales
GROUP BY customer,
         product
ORDER BY customer,
         product;
