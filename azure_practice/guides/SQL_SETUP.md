# SQL practice setup — local and Azure

## Easy story (past tense)
An analyst first ran a salary query in a local database, compared its output with the guide, and then adapted it to the company's Azure database. This was a fictional practice scenario.

## Local WSL2 (no paid resources)
From the `azure_practice` directory, run `uv run solutions/sql_lab.py all` using the shared root uv environment. Alternatively after `bash 01_SETUP.sh`, use `bash 04_RUN_SQL.sh all`. For one exercise replace `all` with its ID. Every exercise creates a fresh in-memory SQLite database; no server or database credentials are needed. SQL fixtures intentionally use their own small schema.

## Azure SQL Database (manual, paid resources may apply)
1. Azure Portal > SQL databases > Create. Select your practice resource group, enter a unique database name and select or create a logical SQL server. Choose an appropriate low-cost tier and review estimated cost before creating.
2. On the logical server > Networking, allow only your current client IP if required. Use an authorized login or Microsoft Entra identity. Do not open broad firewall ranges.
3. Open the database > Query editor (preview), sign in, or connect with a SQL client if the portal editor is unavailable.
4. In a fresh practice database, run the CREATE/INSERT statements from `sql/setup_azure.sql` (provided). Refresh the object browser or query `SELECT * FROM dbo.employees`.
5. Open a numbered guide and paste the query, applying the dialect changes below. Select Run and compare Results with the guide. Use a fresh database to repeat setup, rather than dropping unrelated objects.
6. Delete only the dedicated practice resources when finished. Confirm deletion and review billing.

## Databricks SQL (manual, paid resources may apply)
1. Complete the existing AZURE_SETUP guide. Open the workspace, then SQL Warehouses > select or create authorized compute; review cost and auto-stop settings.
2. Catalog Explorer > choose a dedicated practice catalog and schema with CREATE TABLE permissions. Open SQL Editor > New query, select warehouse and catalog/schema.
3. Execute `sql/setup_databricks.sql` in the practice schema; inspect tables in Catalog Explorer. Run each statement individually if the editor requires it.
4. Paste an exercise query after adapting dialect-specific expressions below. Select Run and inspect Results. Stop compute when finished.

## Dialect changes
Most basic SELECT, joins, CTEs, ranking and row-frame functions are portable; not all SQL files are directly portable. Cloud execution was not tested.

| SQLite syntax | Azure SQL (T-SQL) | Databricks SQL |
|---|---|---|
| LIMIT 2 | SELECT TOP (2) ... ORDER BY ... | LIMIT 2 |
| LIMIT 1 OFFSET 2 | ORDER BY ... OFFSET 2 ROWS FETCH NEXT 1 ROW ONLY | LIMIT 1 OFFSET 2 |
| substr(day,1,7) | LEFT(day,7) | substring(day,1,7) |
| julianday(day)-julianday(other) | DATEDIFF(day,CAST(other AS date),CAST(day AS date)) | datediff(CAST(day AS DATE),CAST(other AS DATE)) |
| julianday(day) as numeric day key | DATEDIFF(day,'1970-01-01',CAST(day AS date)) | datediff(CAST(day AS DATE),DATE '1970-01-01') |
| `||` string concat | CONCAT(...) | CONCAT(...) |
| AVG(integer) | AVG(CAST(value AS decimal(18,4))) | AVG(value) |
| numeric RANGE 6 PRECEDING | use a correlated date-range aggregate; bounded RANGE unsupported | numeric date key with RANGE 6 PRECEDING |

In T-SQL, alias derived tables (e.g. `FROM (SELECT ...) AS x`), prefix CTEs with a semicolon if preceded by another statement, and cast integer averages to decimal. For the 7-day rolling average (164), use a correlated subquery over the same customer and date interval in T-SQL. Use explicit aliases and casts when comparing outputs; null sort order and numeric formatting can differ. SQL exercises 147–148 are SCD previews, not write transactions.
