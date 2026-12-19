-- Group by the complete record to remove identical copies.
SELECT id,
       name,
       salary,
       updated
FROM incoming
GROUP BY id,
         name,
         salary,
         updated
ORDER BY id,
         updated;
