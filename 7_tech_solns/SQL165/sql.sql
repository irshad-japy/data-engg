-- Repeat the first purchase amount beside every order for that customer.
SELECT customer,
       id,
       amount,
       FIRST_VALUE(amount) OVER(PARTITION BY customer
                                ORDER BY day, id) AS first_amount
FROM sales
ORDER BY customer,
         day,
         id;
