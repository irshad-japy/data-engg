SELECT dept,AVG(salary) AS avg_salary FROM employees WHERE dept IS NOT NULL GROUP BY dept ORDER BY dept;
