-- Sum the subtotals with a window to get the denominator.
SELECT product,
       ROUND(100.0 * SUM(amount) / SUM(SUM(amount)) OVER(), 2) AS pct
FROM sales
GROUP BY product
ORDER BY product;
