-- Mark breaks between distinct days, accumulate break flags and summarize each group.
WITH d AS
  (SELECT DISTINCT customer,
                   day
   FROM sales),
     breaks AS
  (SELECT *,
          CASE
              WHEN julianday(day) - julianday(LAG(day) OVER(PARTITION BY customer
                                                            ORDER BY day)) = 1 THEN 0
              ELSE 1
          END AS flag
   FROM d),
     groupset AS
  (SELECT *,
          SUM(flag) OVER(PARTITION BY customer
                         ORDER BY day ROWS UNBOUNDED PRECEDING) AS g
   FROM breaks)
SELECT customer,
       MIN(day) AS start_day,
       MAX(day) AS end_day,
       COUNT(*) AS days
FROM groupset
GROUP BY customer,
         g
ORDER BY customer,
         start_day;
