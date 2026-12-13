SELECT 'missing_salary' AS check_name,COUNT(*) AS failures FROM employees WHERE salary IS NULL UNION ALL SELECT 'duplicate_keys',COUNT(*) FROM (SELECT id FROM incoming GROUP BY id HAVING COUNT(*)>1);
