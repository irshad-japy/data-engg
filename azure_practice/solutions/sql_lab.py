import sqlite3, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/"sql"
expected=json.loads((ROOT/"expected.json").read_text())
ids=list(expected) if len(sys.argv)<2 or sys.argv[1]=="all" else [str(int(sys.argv[1]))]
for n in ids:
    with sqlite3.connect(":memory:") as db:
        db.executescript((ROOT/"setup.sql").read_text())
        cur=db.execute((ROOT/f"{n}.sql").read_text())
        cols=[c[0] for c in cur.description]; rows=[list(r) for r in cur.fetchall()]
        assert {"columns":cols,"rows":rows}==expected[n],f"Mismatch {n}"
        print(f"\n{n}: PASS", " | ".join(cols))
        for row in rows: print(" | ".join("NULL" if v is None else str(v) for v in row))
print(f"\n{len(ids)} SQL exercises passed snapshot comparison")
