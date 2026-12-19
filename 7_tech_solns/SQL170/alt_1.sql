-- Join aggregated pay back to employees to preserve individual salaries.
SELECT e.name,
       e.dept,
       e.salary,
       t.dept_total
FROM employees e
JOIN
  (SELECT dept,
          SUM(salary) AS dept_total
   FROM employees
   GROUP BY dept) t ON t.dept IS e.dept
WHERE e.salary IS NOT NULL
ORDER BY e.dept,
         e.id;
