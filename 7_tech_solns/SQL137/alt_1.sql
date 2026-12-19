-- Match the ISO month prefix. A range is often easier to index.
SELECT id,
       day,
       amount
FROM sales
WHERE day LIKE '2026-01-%'
ORDER BY id;
