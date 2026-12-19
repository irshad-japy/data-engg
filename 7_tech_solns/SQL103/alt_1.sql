-- Number individuals before keeping two rows. ID breaks the salary tie.
WITH ranked AS
  (SELECT *,
          ROW_NUMBER() OVER(
                            ORDER BY salary DESC, id) AS pos
   FROM employees
   WHERE salary IS NOT NULL)
SELECT name,
       salary
FROM ranked
WHERE pos <= 2
ORDER BY pos;
