-- For ID 1 use the following update as the exclusive end of each version. The newest version stays open.
SELECT id,
       name,
       salary,
       updated AS valid_from,
       LEAD(updated) OVER(PARTITION BY id
                          ORDER BY updated) AS valid_to
FROM
  (SELECT DISTINCT *
   FROM incoming)
WHERE id = 1
ORDER BY updated;
