-- Count people with higher pay and add one. This leaves gaps after ties.
SELECT name,
       salary,
       1 +
  (SELECT COUNT(*)
   FROM employees x
   WHERE x.salary > e.salary) AS rnk
FROM employees e
WHERE salary IS NOT NULL
ORDER BY rnk,
         name;
