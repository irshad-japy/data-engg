-- Average orders from the current calendar date and six prior days. B’s February order excludes January.
SELECT customer,
       id,
       day,
       ROUND(AVG(amount) OVER(PARTITION BY customer
                              ORDER BY datediff(day, '1970-01-01') RANGE BETWEEN 6 PRECEDING AND CURRENT ROW), 2) AS avg7
FROM sales
ORDER BY customer,
         day,
         id;
