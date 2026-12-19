-- Use a second copy of employees as a manager directory. Preserve top-level managers.
SELECT e.name,
       m.name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.id
ORDER BY e.id;
