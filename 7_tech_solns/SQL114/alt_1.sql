-- Calculate group sizes in a CTE. Filter them like ordinary rows.
WITH sizes AS
  (SELECT dept,
          COUNT(*) AS n
   FROM employees
   WHERE dept IS NOT NULL
   GROUP BY dept)
SELECT *
FROM sizes
WHERE n >= 3;
