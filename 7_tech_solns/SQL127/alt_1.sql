-- Remove any incoming key that exists in the target.
SELECT DISTINCT i.id
FROM incoming i
WHERE NOT EXISTS
    (SELECT 1
     FROM target t
     WHERE t.id = i.id)
ORDER BY i.id;
