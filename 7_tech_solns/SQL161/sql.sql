-- Divide the change by the previous amount. Skip zero denominators and round the percentage.
WITH r AS
  (SELECT *,
          LAG(amount) OVER(PARTITION BY customer
                           ORDER BY day, id) AS prev
   FROM sales)
SELECT customer,
       id,
       ROUND(100.0 * (amount - prev) / NULLIF(prev, 0), 2) AS pct
FROM r
ORDER BY customer,
         day,
         id;
