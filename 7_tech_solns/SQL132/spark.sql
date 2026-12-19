-- Count records for each ID. Keep IDs that occur more than once even if the salaries differ.
SELECT id,
       COUNT(*) AS n
FROM incoming
GROUP BY id
HAVING COUNT(*) > 1
ORDER BY id;
