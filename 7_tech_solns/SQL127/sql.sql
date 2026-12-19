-- Find incoming IDs absent from the target and remove duplicates.
SELECT id
FROM incoming
EXCEPT
SELECT id
FROM target
ORDER BY id;
