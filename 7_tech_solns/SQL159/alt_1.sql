-- Search later rows for the first following purchase.
SELECT customer,
       id,
       amount,

  (SELECT amount
   FROM sales x
   WHERE x.customer = s.customer
     AND (x.day,
          x.id) > (s.day,
                   s.id)
   ORDER BY day,
            id
   LIMIT 1) AS next_amount
FROM sales s
ORDER BY customer,
         day,
         id;
