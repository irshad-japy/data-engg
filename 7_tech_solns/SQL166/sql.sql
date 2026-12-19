-- Extend the frame through the final purchase so earlier rows can also see the last amount.
SELECT customer,
       id,
       amount,
       LAST_VALUE(amount) OVER(PARTITION BY customer
                               ORDER BY day, id ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS last_amount
FROM sales
ORDER BY customer,
         day,
         id;
