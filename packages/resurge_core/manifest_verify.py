import hashlib,json
from pathlib import Path
def verify(manifest_path):
    root=Path(manifest_path).parents[1]; data=json.loads(Path(manifest_path).read_text()); mismatches=[]
    for item in data.get('files',[]):
        p=root/item['path']
        if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=item['sha256']: mismatches.append(item['path'])
    return {'valid':not mismatches,'mismatches':mismatches,'checked':len(data.get('files',[]))}
