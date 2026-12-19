-- Look one order ahead. Leave the last order of each customer without a successor.
SELECT customer,
       id,
       amount,
       LEAD(amount) OVER(PARTITION BY customer
                         ORDER BY day, id) AS next_amount
FROM sales
ORDER BY customer,
         day,
         id;
