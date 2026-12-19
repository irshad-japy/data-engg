-- Keep only unmatched rows of the left join.
SELECT c.customer
FROM customers c
LEFT JOIN sales s ON c.customer = s.customer
WHERE s.id IS NULL;
