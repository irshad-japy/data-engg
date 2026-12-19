-- Start a session at the first order or after a gap greater than two days. Count starts separately per customer.
WITH gaps AS
  (SELECT *,
          LAG(day) OVER(PARTITION BY customer
                        ORDER BY day, id) AS prev
   FROM sales),
     flags AS
  (SELECT *,
          CASE
              WHEN prev IS NULL
                   OR julianday(day) - julianday(prev) > 2 THEN 1
              ELSE 0
          END AS new_session
   FROM gaps)
SELECT customer,
       id,
       day,
       SUM(new_session) OVER(PARTITION BY customer
                             ORDER BY day, id ROWS UNBOUNDED PRECEDING) AS session_id
FROM flags
ORDER BY customer,
         day,
         id;
