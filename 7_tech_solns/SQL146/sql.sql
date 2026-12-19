-- Join latest pay to existing IDs. Keep only known salaries that changed, excluding new IDs.
WITH latest AS
  (SELECT DISTINCT i.id,
                   i.salary
   FROM incoming i
   WHERE i.updated =
       (SELECT MAX(x.updated)
        FROM incoming x
        WHERE x.id = i.id))
SELECT l.id,
       t.salary AS old_salary,
       l.salary AS new_salary
FROM latest l
JOIN target t ON l.id = t.id
WHERE l.salary <> t.salary
ORDER BY l.id;
