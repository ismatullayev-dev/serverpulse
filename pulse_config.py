import json
from pathlib import Path

def load_config(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    threshold = data.get("disk_threshold",85)
    if type(threshold) not in (int,float) or not 0 < threshold <= 100:
        raise ValueError("disk_threshold must be between 0 and 100")
    for target in data.get("tcp",[]):
        if not isinstance(target["host"],str) or type(target["port"]) is not int or not 1 <= target["port"] <= 65535:
            raise ValueError("Invalid TCP target")
    return data
