-- Compute each benchmark once in a grouped table and join it to employees.
SELECT e.name,
       e.salary
FROM employees e
JOIN
  (SELECT dept,
          AVG(salary) AS mean_pay
   FROM employees
   GROUP BY dept) d ON d.dept = e.dept
WHERE e.salary > d.mean_pay
ORDER BY e.id;
