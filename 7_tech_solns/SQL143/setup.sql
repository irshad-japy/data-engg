CREATE TABLE sales(id INTEGER PRIMARY KEY,customer TEXT,product TEXT,day TEXT,amount INTEGER);
INSERT INTO sales VALUES (1,'A','P1','2026-01-01',100),(2,'A','P2','2026-01-02',50),(3,'A','P1','2026-01-05',30),(4,'B','P2','2026-01-02',70),(5,'B','P1','2026-02-01',90);
CREATE TABLE customers(customer TEXT PRIMARY KEY,city TEXT);
INSERT INTO customers VALUES ('A','Dubai'),('B','Riyadh'),('C','Doha');
