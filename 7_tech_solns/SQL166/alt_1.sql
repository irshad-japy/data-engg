-- Reverse the ordering so the latest purchase becomes the first.
SELECT customer,
       id,
       amount,
       FIRST_VALUE(amount) OVER(PARTITION BY customer
                                ORDER BY day DESC,id DESC) AS last_amount
FROM sales
ORDER BY customer,
         day,
         id;
