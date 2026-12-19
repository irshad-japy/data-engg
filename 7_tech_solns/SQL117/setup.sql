CREATE TABLE employees(id INTEGER PRIMARY KEY,name TEXT,dept TEXT,salary INTEGER,manager_id INTEGER,hire_date TEXT);
INSERT INTO employees VALUES (1,'Ana','IT',120,NULL,'2024-01-01'),(2,'Ben','IT',80,1,'2024-02-01'),(3,'Cara','IT',80,1,'2024-03-01'),(4,'Dev','HR',70,NULL,'2024-01-15'),(5,'Eva','HR',60,4,'2024-04-01'),(6,'Fox',NULL,NULL,1,'2024-05-01');
CREATE TABLE departments(dept TEXT PRIMARY KEY,label TEXT);
INSERT INTO departments VALUES ('IT','Technology'),('HR','People'),('FIN','Finance');
