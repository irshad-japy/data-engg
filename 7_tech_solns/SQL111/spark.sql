-- Combine every sale into one revenue figure.
SELECT SUM(amount) AS revenue
FROM sales;
