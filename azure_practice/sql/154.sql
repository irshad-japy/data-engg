SELECT name,salary,DENSE_RANK() OVER(ORDER BY salary DESC) AS rnk FROM employees WHERE salary IS NOT NULL ORDER BY rnk,name;
