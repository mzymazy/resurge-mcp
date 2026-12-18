import json,shutil,zipfile
from pathlib import Path
root=Path(__file__).parents[1]; out=root/'release'/'resurge-rc1-replay.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for rel in ['replay.sh','README.md','docs','conformance','evidence/release-gate.json','evidence/package-manifest.json','packages/resurge_core','packages/resurge_cli']:
        p=root/rel
        if p.is_file(): z.write(p,rel)
        elif p.is_dir():
            for f in p.rglob('*'):
                if f.is_file() and '__pycache__' not in f.parts: z.write(f,f.relative_to(root))
print(json.dumps({'bundle':str(out),'bytes':out.stat().st_size}))
