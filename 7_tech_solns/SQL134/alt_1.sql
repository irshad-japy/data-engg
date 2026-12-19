-- Keep rows for which no newer date exists, including tied latest versions.
SELECT DISTINCT id,
                name,
                salary
FROM incoming i
WHERE updated IS NOT NULL
  AND NOT EXISTS
    (SELECT 1
     FROM incoming x
     WHERE x.id = i.id
       AND x.updated > i.updated)
ORDER BY id;
