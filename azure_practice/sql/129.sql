SELECT name,salary FROM employees e WHERE salary>(SELECT AVG(salary) FROM employees x WHERE x.dept=e.dept) ORDER BY id;
