import json,hashlib
from pathlib import Path
def build_bundle(root: str|Path, output: str|Path):
    root=Path(root); entries=[]
    for p in sorted(root.rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts:
            entries.append({'path':str(p.relative_to(root)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
    Path(output).write_text(json.dumps({'format':'resurge-replay-bundle-v0.1','entries':entries},indent=2))
