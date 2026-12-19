-- Average this order and up to two earlier orders. Use available rows at the beginning.
SELECT customer,
       id,
       amount,
       ROUND(AVG(amount) OVER(PARTITION BY customer
                              ORDER BY day, id ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg
FROM sales
ORDER BY customer,
         day,
         id;
