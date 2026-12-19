-- Skip one distinct salary. A scalar subquery returns null for an empty result.
SELECT
  (SELECT DISTINCT salary
   FROM employees
   WHERE salary IS NOT NULL
   ORDER BY salary DESC
   LIMIT 1
   OFFSET 1) AS second_salary;
