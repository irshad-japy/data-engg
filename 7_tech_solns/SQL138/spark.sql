-- Subtract January 1 from each sale date. The starting day has offset zero.
SELECT id,
       datediff(day, '2026-01-01') AS days
FROM sales
ORDER BY id;
