CREATE TABLE incoming(id INTEGER,name TEXT,salary INTEGER,updated TEXT);
INSERT INTO incoming VALUES (1,'Ana',100,'2026-01-01'),(1,'Ana',120,'2026-01-02'),(2,'Ben',80,'2026-01-01'),(2,'Ben',80,'2026-01-01'),(7,'Gia',95,'2026-01-03');
CREATE TABLE target(id INTEGER PRIMARY KEY,name TEXT,salary INTEGER);
INSERT INTO target VALUES (1,'Ana',100),(2,'Ben',80),(8,'Hal',50);
