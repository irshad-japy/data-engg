-- Subtract the previous amount from the current amount. A negative change indicates a drop.
SELECT customer,
       id,
       amount,
       amount - LAG(amount) OVER(PARTITION BY customer
                                 ORDER BY day, id) AS delta
FROM sales
ORDER BY customer,
         day,
         id;
