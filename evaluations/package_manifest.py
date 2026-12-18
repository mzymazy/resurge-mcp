import hashlib,json
from pathlib import Path

def main():
    root=Path(__file__).parents[1]; files=[]
    for p in sorted(root.rglob('*')):
        if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts and p.name not in {'package-manifest.json','manifest-verification.json'}:
            files.append({'path':str(p.relative_to(root)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
    print(json.dumps({'file_count':len(files),'files':files},indent=2))
if __name__=='__main__': main()
