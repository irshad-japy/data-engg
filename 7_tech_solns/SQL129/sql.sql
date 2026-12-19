-- Attach the departmental average to every employee before filtering. Exclude missing department codes.
SELECT name,
       salary
FROM employees e
WHERE salary >
    (SELECT AVG(salary)
     FROM employees x
     WHERE x.dept = e.dept)
ORDER BY id;
