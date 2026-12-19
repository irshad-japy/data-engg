-- Keep each shared ID once.
SELECT id
FROM incoming INTERSECT
SELECT id
FROM target
ORDER BY id;
