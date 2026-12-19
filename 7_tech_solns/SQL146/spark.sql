-- Join latest pay to existing IDs. Keep only known salaries that changed, excluding new IDs.
WITH latest AS
  (SELECT DISTINCT i.id,
                   i.salary
   FROM incoming i
   JOIN
     (SELECT id,
             MAX(updated) AS newest
      FROM incoming
      GROUP BY id) x ON x.id = i.id
   AND x.newest = i.updated)
SELECT l.id,
       t.salary AS old_salary,
       l.salary AS new_salary
FROM latest l
JOIN target t ON l.id = t.id
WHERE l.salary <> t.salary
ORDER BY l.id;
