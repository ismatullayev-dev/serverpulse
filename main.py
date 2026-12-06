"""Local server health checks without external packages."""
import json, shutil, socket, time, argparse
def disk_health(path="/", threshold=90):
    total, used, free = shutil.disk_usage(path)
    percent = round(100*used/total,2)
    return {"used_percent":percent,"healthy":percent<threshold}
def tcp_health(host, port, timeout=2):
    start=time.monotonic()
    try:
        with socket.create_connection((host,port),timeout):
            return {"healthy":True,"latency_ms":round((time.monotonic()-start)*1000,2)}
    except OSError:
        return {"healthy":False,"latency_ms":None}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--path",default="/")
    p.add_argument("--host",default="localhost")
    p.add_argument("--port",type=int,default=80)
    a=p.parse_args()
    report={"disk":disk_health(a.path),"tcp":tcp_health(a.host,a.port)}
    print(json.dumps(report,indent=2))
    return int(not all(v["healthy"] for v in report.values()))
if __name__=="__main__":
    raise SystemExit(main())
