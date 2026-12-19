-- Filter each sum separately and substitute zero for an absent product.
SELECT customer,
       COALESCE(SUM(amount) FILTER(
                                   WHERE product = 'P1'), 0) AS p1,
       COALESCE(SUM(amount) FILTER(
                                   WHERE product = 'P2'), 0) AS p2
FROM sales
GROUP BY customer
ORDER BY customer;
