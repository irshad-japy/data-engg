-- Include January 1 and stop immediately before February 1.
SELECT id,
       day,
       amount
FROM sales
WHERE day >= '2026-01-01'
  AND day < '2026-02-01'
ORDER BY id;
