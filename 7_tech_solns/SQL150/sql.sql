-- Compare raw revenue with the sum of customer totals. A nonzero difference signals a mismatch.
WITH totals AS
  (SELECT customer,
          SUM(amount) AS total
   FROM sales
   GROUP BY customer)
SELECT
  (SELECT SUM(amount)
   FROM sales) AS source_total,
       SUM(total) AS grouped_total,

  (SELECT SUM(amount)
   FROM sales) - SUM(total) AS difference
FROM totals;
