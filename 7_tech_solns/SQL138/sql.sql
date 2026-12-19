-- Subtract January 1 from each sale date. The starting day has offset zero.
SELECT id,
       CAST(julianday(day) - julianday('2026-01-01') AS INTEGER) AS days
FROM sales
ORDER BY id;
