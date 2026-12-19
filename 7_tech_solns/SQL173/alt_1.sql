-- Select the maximum date for each ID. This assumes one distinct version per ID and date.
SELECT DISTINCT *
FROM incoming i
WHERE updated =
    (SELECT MAX(updated)
     FROM incoming x
     WHERE x.id = i.id)
ORDER BY id;
