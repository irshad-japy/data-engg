-- Remove identical copies and select the newest version per ID. Add a stable event key if different updates share a timestamp.
WITH r AS
  (SELECT *,
          ROW_NUMBER() OVER(PARTITION BY id
                            ORDER BY updated DESC) AS rn
   FROM
     (SELECT DISTINCT *
      FROM incoming))
SELECT id,
       name,
       salary,
       updated
FROM r
WHERE rn = 1
ORDER BY id;
