# Azure setup: shared click-by-click baseline
Use a new resource group and an isolated practice database/schema. All service runs cost money; no resources are provisioned automatically by this ZIP. Names below are examples; storage and factory names must be globally unique. Choose a region where all services and compute are available.

## Resource group and ADLS
1. Sign in at https://portal.azure.com > search Resource groups > Create. Select enabled subscription, name `rg-data-practice`, region of choice > Review + create > Create.
2. Search Storage accounts > Create > choose same RG > enter globally unique lowercase account name, Standard performance, LRS redundancy. Advanced > enable hierarchical namespace. Review + create.
3. Open account > Data storage > Containers > + Container > `practice` private. Open container > Add directory `landing`, `archive`, `processed`, `raw` as needed. Upload `data/sales.csv` if practicing local CSV (lab 76 overwrites it with SQL fixture including modified_at).
4. Access control (IAM) > Add role assignment > Storage Blob Data Contributor > assign to your user and later the ADF managed identity. Allow propagation. Keep public anonymous access disabled.

## Azure SQL
1. Search SQL databases > Create > RG above > database `practice_db` > create logical server with unique name, same region, choose supported authentication and store credentials securely. Choose smallest suitable database compute; check estimated cost. Set backup redundancy appropriate for disposable lab.
2. Server > Networking > permit your client IP for setup; avoid broadly opening access. For ADF use an approved network route (managed private endpoint or explicitly configured integration runtime/firewall). Public Azure-services firewall exception is broad; only use if acceptable for isolated lab and remove afterward.
3. Database > Query editor or connect via SQL client. Run `adf/setup.sql`, splitting at GO if editor does not support batch separator. Verify SELECT * FROM dbo.sales returns 5; SELECT SUM(amount) FROM dbo.sales returns 340.
4. For SQL authentication, create a dedicated lab account with rights to the practice DB, not a production administrator. For managed identity, configure Entra admin and database user/permissions before connecting.

## ADF
1. Search Data factories > Create > RG, unique name, region > V2 > Review + create. Open resource > Open Azure Data Factory Studio.
2. Factory resource > Identity > System assigned On > Save if not already enabled. Assign its identity Storage Blob Data Contributor on practice storage.
3. Studio > Manage > Linked services > New > Azure Data Lake Storage Gen2 > name LS_ADLS, managed identity, select account > Test connection > Create. New Azure SQL Database > LS_SQL > select server/database, approved auth and IR > Test connection > Create.
4. Author > Datasets > New dataset > Azure Data Lake Storage Gen2 > DelimitedText > DS_CSV > LS_ADLS, first row as header. Parameters tab: folder and file strings. Connection: filesystem practice, directory `@dataset().folder`, filename `@dataset().file` using Add dynamic content. Add DS_FOLDER using same connector with directory only, no file.
5. New dataset > Azure SQL Database > DS_SQL > LS_SQL. Parameters: table string. Connection table schema dbo, table dynamic `@dataset().table`. For query-mode activities select DS_SQL and any valid table parameter. In Copy activity bind dataset parameters under Source/Sink. Set folder/file on each use; for lab 77 use sales_stage. Import mappings when needed, especially SQL types.
6. Author > Pipelines > New > name PL_076, drag Copy data, Source DS_SQL table sales; Sink DS_CSV folder landing file sales.csv. Debug > verify 5 rows; Publish all. Use this baseline for other labs. In watermark labs add distinct run filenames, guard empty/new watermark, and configure procedure parameters explicitly. A full production retry strategy requires transactional merge/deduplication, not just advancing a watermark.

## Databricks
1. Portal > Azure Databricks > Create > RG, unique workspace, compatible tier (Unity Catalog support), region > Review + create. Open workspace > Launch workspace.
2. Catalog Explorer > choose an authorized catalog or create dedicated catalog `practice_catalog` if allowed > Create schema `practice`. Confirm CREATE TABLE and USE privileges. If metastore/catalog unavailable, request admin setup; do not silently substitute production catalog.
3. Compute > Create compute > single node or smallest supported compute, compatible runtime with Spark/Delta features, short auto termination. Attach notebook; serverless may be used if supported by lab. Check estimated cost.
4. Workspace > create folder `practice100` > Import notebook .py files (Databricks source format). Set schema widget to practice_catalog.practice (or your actual dedicated schema). Run first cell again after changing widget. Run remaining cell(s).
5. For Auto Loader use Catalog Explorer > schema > Create volume, managed, name `practice_files`; grant read/write volume privileges. Set volume widget `/Volumes/practice_catalog/practice/practice_files`. Inspect files and stream output. For external tables and capstone use authorized ADLS external location configured by admin using access connector and storage credential; grant only needed privileges. Set capstone source_path to `abfss://practice@ACCOUNT.dfs.core.windows.net/landing/sales.csv`.
6. ADF > Manage > Linked services > New Azure Databricks > LS_DBX. Choose workspace, supported authentication (prefer managed identity when configured), compute option and permissions; Test connection. Import capstone.py and lab_069. ADF notebook activity Settings > notebook path > Base parameters. Ensure job identity can access table/schema and storage.

## Cleanup
Stop Databricks compute, cancel active jobs, disable triggers, export logs and results. Remove dedicated external files/tables if authorized. Portal > Resource groups > rg-data-practice > check all resources belong only to this lab > Delete resource group > type exact group name > Delete. Verify resources and any separately created managed resource groups, metastore objects or external locations; do not delete shared assets. Check Cost Management afterward (billing can lag).

## Official references
- https://learn.microsoft.com/en-us/azure/data-factory/tutorial-incremental-copy-portal
- https://learn.microsoft.com/en-us/azure/data-factory/tutorial-incremental-copy-multiple-tables-portal
- https://learn.microsoft.com/en-us/azure/data-factory/transform-data-using-databricks-notebook
- https://learn.microsoft.com/en-us/azure/databricks/getting-started/etl-quick-start
- https://learn.microsoft.com/en-us/azure/databricks/jobs/jobs-quickstart
- https://learn.microsoft.com/en-us/azure/databricks/ingestion/cloud-object-storage/auto-loader/unity-catalog
Portal labels and availability can differ by region, permissions and UI revision.

## Easy story (past tense)
A team created a dedicated practice resource group, configured storage and connections, ran its exercises and removed the resources afterward.
