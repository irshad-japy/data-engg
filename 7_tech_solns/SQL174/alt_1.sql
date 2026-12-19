-- Compute an elapsed-day flag with a default of three for the first row. Accumulate flags per customer.
WITH events AS
  (SELECT *,
          COALESCE(julianday(day) - julianday(LAG(day) OVER(PARTITION BY customer
                                                            ORDER BY day, id)), 3) AS gap
   FROM sales)
SELECT customer,
       id,
       day,
       SUM(CASE
               WHEN gap > 2 THEN 1
               ELSE 0
           END) OVER(PARTITION BY customer
                     ORDER BY day, id ROWS UNBOUNDED PRECEDING) AS session_id
FROM events
ORDER BY customer,
         day,
         id;
