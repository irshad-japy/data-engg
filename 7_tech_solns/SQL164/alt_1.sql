-- Filter the last seven calendar dates with an inclusive range.
SELECT customer,
       id,
       day,
       ROUND(
               (SELECT AVG(amount)
                FROM sales x
                WHERE x.customer = s.customer
                  AND x.day BETWEEN date(s.day, '-6 days') AND s.day),2) AS avg7
FROM sales s
ORDER BY customer,
         day,
         id;
