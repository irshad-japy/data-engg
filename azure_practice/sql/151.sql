SELECT name,salary,ROW_NUMBER() OVER(ORDER BY salary DESC,id) AS rn FROM employees WHERE salary IS NOT NULL ORDER BY rn;
