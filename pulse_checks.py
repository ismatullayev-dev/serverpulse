import shutil
import socket
import time
from pathlib import Path

def disk_check(path, threshold=85):
    usage = shutil.disk_usage(Path(path))
    percent = round(100 * usage.used / usage.total, 2)
    return {"name":"disk", "target":str(path), "ok":percent < threshold,
            "used_percent":percent, "free_bytes":usage.free}

def tcp_check(host, port, timeout=2):
    start = time.monotonic()
    try:
        with socket.create_connection((host, port), timeout):
            return {"name":"tcp","target":f"{host}:{port}","ok":True,
                    "latency_ms":round((time.monotonic()-start)*1000,2)}
    except OSError:
        return {"name":"tcp","target":f"{host}:{port}","ok":False,"error":"Connection failed"}
