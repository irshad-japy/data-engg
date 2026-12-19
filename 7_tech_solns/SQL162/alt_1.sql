-- Sum every order up to the current date and ID for this customer.
SELECT customer,
       id,
       amount,

  (SELECT SUM(amount)
   FROM sales x
   WHERE x.customer = s.customer
     AND (x.day,
          x.id) <= (s.day,
                    s.id)) AS running
FROM sales s
ORDER BY customer,
         day,
         id;
