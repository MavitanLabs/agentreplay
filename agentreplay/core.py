import json
from pathlib import Path

def events(path, run_id=None):
    rows=[json.loads(x) for x in Path(path).read_text().splitlines() if x.strip()]
    return [e for r in rows if run_id is None or r.get("run_id")==run_id for e in r.get("events", [])]

def compare(left, right):
    a,b=events(left),events(right)
    return {"left_events":len(a), "right_events":len(b), "delta":len(b)-len(a), "types_added":sorted({x.get("type") for x in b}-{x.get("type") for x in a})}
