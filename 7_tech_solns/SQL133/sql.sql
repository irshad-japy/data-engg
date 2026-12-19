-- Compare all four fields so two versions of Ana survive while identical Ben rows collapse.
SELECT DISTINCT id,
                name,
                salary,
                updated
FROM incoming
ORDER BY id,
         updated;
