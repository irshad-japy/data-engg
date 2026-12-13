SELECT name,dept,ROUND(100.0*salary/NULLIF(SUM(salary) OVER(PARTITION BY dept),0),2) AS pct FROM employees WHERE salary IS NOT NULL ORDER BY dept,id;
