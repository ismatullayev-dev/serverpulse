from pulse_checks import disk_check, tcp_check

def monitor(config):
    results = []
    for path in config.get("disks", ["."]):
        try:
            results.append(disk_check(path,config.get("disk_threshold",85)))
        except OSError:
            results.append({"name":"disk","target":path,"ok":False,"error":"Disk unavailable"})
    for target in config.get("tcp",[]):
        results.append(tcp_check(target["host"],target["port"]))
    return results

def healthy(results):
    return bool(results) and all(item["ok"] for item in results)
