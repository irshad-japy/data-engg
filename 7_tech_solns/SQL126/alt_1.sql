-- Join on ID then remove repeated matches.
SELECT DISTINCT i.id
FROM incoming i
JOIN target t ON i.id = t.id
ORDER BY i.id;
