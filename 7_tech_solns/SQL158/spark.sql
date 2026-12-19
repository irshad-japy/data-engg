-- Look one order back within this customer. The first row has no previous amount.
SELECT customer,
       id,
       amount,
       LAG(amount) OVER(PARTITION BY customer
                        ORDER BY day, id) AS previous
FROM sales
ORDER BY customer,
         day,
         id;
