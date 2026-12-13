from pathlib import Path
import csv,sqlite3,tempfile,shutil,json
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp);(p/'landing').mkdir();(p/'archive').mkdir()
 db=sqlite3.connect(':memory:');db.execute('CREATE TABLE sales(order_id INTEGER, amount INTEGER)')
 rows=list(csv.DictReader((root/'data/sales.csv').open()));db.executemany('INSERT INTO sales VALUES (?,?)',[(r['order_id'],r['amount']) for r in rows])
 print('INPUT',rows);shutil.copy(root/'data/sales.csv',p/'landing/sales.csv');print('COPY',len(rows))
 config=['sales','departments'];print('LOOKUP',config)
 for name in config: print('FOREACH',name)
 print('GET METADATA',[x.name for x in (p/'landing').iterdir()])
 old=3;high=db.execute('SELECT MAX(order_id) FROM sales').fetchone()[0];delta=db.execute('SELECT * FROM sales WHERE order_id>? AND order_id<=?',(old,high)).fetchall();print('WATERMARK',old,high,delta);assert len(delta)==2
 shutil.copy(p/'landing/sales.csv',p/'archive/sales.csv');assert (p/'archive/sales.csv').exists();(p/'landing/sales.csv').unlink()
 print('ARCHIVE verified; source removed inside temporary sandbox')
 assert db.execute('SELECT SUM(amount) FROM sales').fetchone()[0]==340
 print('PASS local simulation only')
