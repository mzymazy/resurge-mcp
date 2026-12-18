"""Append-only coma-facts v0.1 compatible records."""
import json
from pathlib import Path

REQUIRED = ("ts", "agent", "key", "value", "status", "source")
STATUSES = {"VERIFIED", "TODO_VERIFY", "STALE"}
SOURCES = {"实测", "文档", "推测", "项目定义"}


def validate_fact(fact: dict) -> list[str]:
    errors = [f"missing:{k}" for k in REQUIRED if k not in fact]
    if fact.get("status") not in STATUSES:
        errors.append("invalid:status")
    if fact.get("source") not in SOURCES:
        errors.append("invalid:source")
    return errors


def append_fact(path: str | Path, fact: dict) -> None:
    errors = validate_fact(fact)
    if errors:
        raise ValueError(",".join(errors))
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(fact, ensure_ascii=False, sort_keys=True) + "\n")
