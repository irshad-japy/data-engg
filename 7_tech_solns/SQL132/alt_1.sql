-- Count occurrences beside every row before reducing to one entry per repeated key.
WITH x AS
  (SELECT id,
          COUNT(*) OVER(PARTITION BY id) AS n
   FROM incoming)
SELECT DISTINCT id,
                n
FROM x
WHERE n > 1
ORDER BY id;
