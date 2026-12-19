-- Use the year and month together so January in different years stays separate.
SELECT substr(day, 1, 7) AS month,
       SUM(amount) AS total
FROM sales
GROUP BY substr(day, 1, 7)
ORDER BY month;
