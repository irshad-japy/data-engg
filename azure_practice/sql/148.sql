SELECT id,name,salary,updated AS valid_from,LEAD(updated) OVER(PARTITION BY id ORDER BY updated) AS valid_to FROM (SELECT DISTINCT * FROM incoming) WHERE id=1 ORDER BY updated;
