WITH r AS (SELECT name,salary,DENSE_RANK() OVER(ORDER BY salary DESC) AS dr FROM employees WHERE salary IS NOT NULL) SELECT * FROM r WHERE dr=2 ORDER BY name;
