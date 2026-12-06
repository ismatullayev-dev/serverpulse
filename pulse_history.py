import json
from pathlib import Path
from datetime import datetime, timezone

def append_result(path, results):
    record = {"time":datetime.now(timezone.utc).isoformat(),"checks":results}
    with Path(path).open("a",encoding="utf-8") as handle:
        handle.write(json.dumps(record)+"\n")
    return record

def read_history(path):
    file = Path(path)
    if not file.exists():
        return []
    return [json.loads(line) for line in file.read_text(encoding="utf-8").splitlines() if line.strip()]
