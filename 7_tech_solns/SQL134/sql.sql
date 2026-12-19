-- Find the maximum update date within each ID. Keep distinct rows on that date.
WITH x AS
  (SELECT id,
          MAX(updated) AS latest
   FROM incoming
   GROUP BY id)
SELECT DISTINCT i.id,
                i.name,
                i.salary
FROM incoming i
JOIN x ON i.id = x.id
AND i.updated = x.latest
ORDER BY i.id;
