-- Run in a NEW dedicated practice database. Do not rerun in an existing database.
CREATE TABLE dbo.sales(order_id int PRIMARY KEY, customer varchar(10), product varchar(10), country varchar(30), day date, amount int, delivered date, modified_at datetime2);
INSERT dbo.sales VALUES (1,'A','P1','US','2026-01-01',100,'2026-01-03','2026-01-01'),(2,'A','P2','USA','2026-01-02',50,'2026-01-04','2026-01-01'),(3,'B','P1','United States','2026-01-02',70,'2026-01-03','2026-01-01'),(4,'A','P1','US','2026-01-05',30,'2026-01-06','2026-01-02'),(5,'B','P2','UK','2026-02-01',90,'2026-02-03','2026-01-03');
SELECT TOP 0 * INTO dbo.sales_stage FROM dbo.sales;
CREATE TABLE dbo.departments(dept varchar(10),manager varchar(20)); INSERT dbo.departments VALUES ('IT','Ira'),('HR','Hana'),('FIN','Finn');
CREATE TABLE dbo.ingest_config(source_table sysname,target_file varchar(100)); INSERT dbo.ingest_config VALUES ('sales','sales.csv'),('departments','departments.csv');
CREATE TABLE dbo.watermark(entity varchar(30) PRIMARY KEY,watermark datetime2); INSERT dbo.watermark VALUES ('sales','2026-01-01');
CREATE TABLE dbo.id_watermark(entity varchar(30) PRIMARY KEY,last_id int); INSERT dbo.id_watermark VALUES ('sales',3);
CREATE TABLE dbo.audit(run_id varchar(100) PRIMARY KEY,status varchar(20),rows_copied int,start_time datetime2,end_time datetime2);
GO
CREATE PROCEDURE dbo.usp_set_watermark @entity varchar(30),@value datetime2 AS UPDATE dbo.watermark SET watermark=@value WHERE entity=@entity AND watermark<@value;
GO
CREATE PROCEDURE dbo.usp_set_id @entity varchar(30),@value int AS UPDATE dbo.id_watermark SET last_id=@value WHERE entity=@entity AND last_id<@value;
GO
CREATE PROCEDURE dbo.usp_audit @run_id varchar(100),@status varchar(20),@rows_copied int AS
BEGIN
 SET NOCOUNT ON;
 IF EXISTS(SELECT 1 FROM dbo.audit WHERE run_id=@run_id) UPDATE dbo.audit SET status=@status,rows_copied=@rows_copied,end_time=SYSUTCDATETIME() WHERE run_id=@run_id;
 ELSE INSERT dbo.audit VALUES(@run_id,@status,@rows_copied,SYSUTCDATETIME(),CASE WHEN @status='RUNNING' THEN NULL ELSE SYSUTCDATETIME() END);
END;
GO
