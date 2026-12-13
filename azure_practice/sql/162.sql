SELECT customer,id,amount,SUM(amount) OVER(PARTITION BY customer ORDER BY day,id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running FROM sales ORDER BY customer,day,id;
