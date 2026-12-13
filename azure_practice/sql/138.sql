SELECT id,CAST(julianday(day)-julianday('2026-01-01') AS INTEGER) AS days FROM sales ORDER BY id;
