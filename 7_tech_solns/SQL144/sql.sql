-- Exclude the old watermark and include the new endpoint so adjacent batches do not overlap.
SELECT DISTINCT id,
                name,
                salary,
                updated
FROM incoming
WHERE updated > '2026-01-01'
  AND updated <= '2026-01-03'
ORDER BY id;
