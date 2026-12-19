-- Combine latest incoming versions with untouched target IDs. Preview the merged state without writing to the target.
WITH latest AS
  (SELECT DISTINCT i.id,
                   i.name,
                   i.salary
   FROM incoming i
   JOIN
     (SELECT id,
             MAX(updated) AS newest
      FROM incoming
      GROUP BY id) x ON x.id = i.id
   AND x.newest = i.updated)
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
