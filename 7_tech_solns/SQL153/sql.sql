-- Give tied people the same first position. Two people at rank 2 push Dev to rank 4.
SELECT name,
       salary,
       RANK() OVER(
                   ORDER BY salary DESC) AS rnk
FROM employees
WHERE salary IS NOT NULL
ORDER BY rnk,
         name;
