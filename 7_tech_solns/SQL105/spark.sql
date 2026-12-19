-- Keep employees in either listed department.
SELECT name,
       dept
FROM employees
WHERE dept IN ('IT',
               'HR')
ORDER BY id;
