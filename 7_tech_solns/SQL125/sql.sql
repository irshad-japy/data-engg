-- Stack IDs while keeping every repeated occurrence.
SELECT id
FROM incoming
UNION ALL
SELECT id
FROM target
ORDER BY id;
