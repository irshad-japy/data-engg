SELECT MAX(salary) AS second_salary FROM employees WHERE salary<(SELECT MAX(salary) FROM employees);
