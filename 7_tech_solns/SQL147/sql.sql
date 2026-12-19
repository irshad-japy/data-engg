-- Combine latest incoming versions with untouched target IDs. Preview the merged state without writing to the target.
WITH latest AS
  (SELECT DISTINCT i.id,
                   i.name,
                   i.salary
   FROM incoming i
   WHERE i.updated =
       (SELECT MAX(x.updated)
        FROM incoming x
        WHERE x.id = i.id))
SELECT *
FROM latest
UNION ALL
SELECT *
FROM target t
WHERE NOT EXISTS
    (SELECT 1
     FROM latest l
     WHERE l.id = t.id)
ORDER BY id;
