SELECT d.dept FROM departments d LEFT JOIN employees e ON d.dept=e.dept WHERE e.id IS NULL ORDER BY d.dept;
