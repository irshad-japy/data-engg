SELECT customer,id,amount,LAG(amount) OVER(PARTITION BY customer ORDER BY day,id) AS previous FROM sales ORDER BY customer,day,id;
