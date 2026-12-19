-- Process IDs above the last completed ID. This assumes append-only increasing keys.
SELECT *
FROM sales
WHERE id > 3
ORDER BY id;
