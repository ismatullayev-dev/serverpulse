import argparse
import json
from pulse_config import load_config
from pulse_service import monitor, healthy
from pulse_history import append_result, read_history

def main():
    parser = argparse.ArgumentParser(description="ServerPulse local monitoring")
    parser.add_argument("--config",default="pulse.example.json")
    parser.add_argument("--history",default="pulse-history.jsonl")
    parser.add_argument("--report",action="store_true")
    args = parser.parse_args()
    if args.report:
        rows = read_history(args.history)
        print(json.dumps(rows[-10:],indent=2))
        return 0
    results = monitor(load_config(args.config))
    print(json.dumps(append_result(args.history,results),indent=2))
    return 0 if healthy(results) else 1

if __name__ == "__main__":
    raise SystemExit(main())
