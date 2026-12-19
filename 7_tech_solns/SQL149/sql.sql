-- Count missing salaries and repeated keys separately. Each repeated key contributes one failure.
SELECT 'missing_salary' AS check_name,
       COUNT(*) AS failures
FROM employees
WHERE salary IS NULL
UNION ALL
SELECT 'duplicate_keys',
       COUNT(*)
FROM
  (SELECT id
   FROM incoming
   GROUP BY id
   HAVING COUNT(*) > 1);
