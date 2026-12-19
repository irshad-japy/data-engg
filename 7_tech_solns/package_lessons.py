"""Build only audience-facing files. Never include hidden files or local settings."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json,hashlib

root=Path(__file__).resolve().parent
out=root/"youtube_zips"
out.mkdir(exist_ok=True)
manifest=[]
for number in range(101,176):
    name=f"SQL{number}"
    folder=root/name
    archive=out/(name+".zip")
    allowed=["README.md","CLOUD.md","setup.sql","sql.sql","spark.sql","pandas_solution.py",
             "pyspark_solution.py","run.py","databricks.py","adf_pipeline.json","aws_glue.py","expected.json"]
    allowed.extend(sorted(f.name for f in folder.glob("alt_*.sql")))
    allowed.extend(f.name for f in sorted(folder.glob("*.csv")) if f.stem in {"employees","sales","incoming","departments","customers","target"})
    with ZipFile(archive,"w",ZIP_DEFLATED) as z:
        for file in allowed:
            data=(folder/file).read_bytes()
            if file.endswith(".py"):
                compile(data,file,"exec")
            if file.endswith(".json"):
                json.loads(data)
            z.writestr(name+"/"+file,data)
        z.writestr(name+"/pyproject.toml",f"""[project]
name = "practice-{name.lower()}"
version = "1.0.0"
requires-python = ">=3.12,<3.13"
dependencies = ["pandas==2.3.3", "pyspark==3.5.3"]
""")
    with ZipFile(archive) as z:
        if z.testzip():raise ValueError(archive)
    manifest.append(hashlib.sha256(archive.read_bytes()).hexdigest()+"  "+archive.name)
(out/"SHA256SUMS").write_text("\n".join(manifest)+"\n")
print(len(manifest),"ZIP files verified")
