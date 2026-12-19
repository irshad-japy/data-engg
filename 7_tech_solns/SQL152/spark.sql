-- Restart numbering for every department. Keep its first person after sorting by pay and ID.
WITH ranked AS
  (SELECT name,
          dept,
          salary,
          ROW_NUMBER() OVER(PARTITION BY dept
                            ORDER BY salary DESC, id) AS rn
   FROM employees
   WHERE salary IS NOT NULL)
SELECT *
FROM ranked
WHERE rn = 1
ORDER BY dept;
