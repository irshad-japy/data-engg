-- Stack both lists and remove repeated IDs.
SELECT id
FROM incoming
UNION
SELECT id
FROM target
ORDER BY id;
