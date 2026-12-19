-- Give missing pay its own label before classifying known salaries.
SELECT name,
       CASE
           WHEN salary IS NULL THEN 'Unknown'
           WHEN salary >= 100 THEN 'High'
           ELSE 'Standard'
       END AS band
FROM employees
ORDER BY id;
