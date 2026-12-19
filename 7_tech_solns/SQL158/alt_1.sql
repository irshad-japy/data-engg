-- Search earlier rows in reverse date and ID order to find the nearest predecessor.
SELECT customer,
       id,
       amount,

  (SELECT amount
   FROM sales x
   WHERE x.customer = s.customer
     AND (x.day,
          x.id) < (s.day,
                   s.id)
   ORDER BY day DESC,id DESC
   LIMIT 1) AS previous
FROM sales s
ORDER BY customer,
         day,
         id;
