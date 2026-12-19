-- Collapse repeated dates first. Within each streak the date minus its sequence number stays constant. Summarize each streak.
WITH days AS
  (SELECT DISTINCT customer,
                   day
   FROM sales),
     r AS
  (SELECT *,
          datediff(day, '1970-01-01') - ROW_NUMBER() OVER(PARTITION BY customer
                                                          ORDER BY day) AS island
   FROM days)
SELECT customer,
       MIN(day) AS start_day,
       MAX(day) AS end_day,
       COUNT(*) AS days
FROM r
GROUP BY customer,
         island
ORDER BY customer,
         start_day;
