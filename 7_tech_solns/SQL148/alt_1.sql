-- Look up the smallest later date to close the current version.
SELECT DISTINCT id,
                name,
                salary,
                updated AS valid_from,

  (SELECT MIN(updated)
   FROM incoming x
   WHERE x.id = i.id
     AND x.updated > i.updated) AS valid_to
FROM incoming i
WHERE id = 1
ORDER BY updated;
