"""Stable JSON replay summaries for deterministic evaluation."""
import hashlib
import json
from pathlib import Path


def canonical_digest(value: object) -> str:
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def replay_file(path: str | Path) -> dict:
    records = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            records.append(json.loads(line))
    return {"records": len(records), "digest": canonical_digest(records)}
