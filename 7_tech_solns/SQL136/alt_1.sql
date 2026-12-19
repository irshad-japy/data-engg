-- Format the ISO date as a year and month using SQLite date functions.
SELECT strftime('%Y-%m', day) AS month,
       SUM(amount) AS total
FROM sales
GROUP BY month
ORDER BY month;
