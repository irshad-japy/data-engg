SELECT customer,id,amount,LEAD(amount) OVER(PARTITION BY customer ORDER BY day,id) AS next_amount FROM sales ORDER BY customer,day,id;
