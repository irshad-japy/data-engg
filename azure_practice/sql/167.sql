SELECT name,salary,NTILE(4) OVER(ORDER BY salary DESC,id) AS bucket FROM employees WHERE salary IS NOT NULL ORDER BY bucket,salary DESC,id;
