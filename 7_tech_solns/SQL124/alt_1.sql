-- Combine all rows first and deduplicate the final set.
SELECT DISTINCT id
FROM
  (SELECT id
   FROM incoming
   UNION ALL SELECT id
   FROM target)
ORDER BY id;
