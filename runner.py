"""Offline only. Case files use the JSON subset of YAML 1.2."""
import argparse
import json
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parent

def replay(path, mode):
    case = json.loads(path.read_text(encoding="utf8"))
    key = case["metric"]
    run = uuid4().hex
    controls, signals = case["controls"], case["signals"]
    if len(controls) != 2 or len(signals) != 3 or path.stem != case["id"]:
        raise ValueError("Invalid fixture")
    events, alerts = [], []
    injected = False
    for i, value in enumerate(controls + (signals * 4)[:10]):
        common = dict(run_id=run, event_id=i, case=path.stem)
        events.append(dict(**common, kind="event", source=case["source"],
                           time_s=i*60, **{key:value}))
        if value < case["threshold"]:
            continue
        fault = mode if not injected else "normal"
        injected = True
        if fault == "missed":
            continue
        alerts.append(dict(**common, kind="alert", rule=path.stem+"-01",
                           time_s=i*60 + (31 if fault == "late" else 2)))
    # Score against fixture labels, independently of the alert threshold.
    hits = [x["event_id"] for x in alerts]
    expected = set(range(2,12))
    delays = [x["time_s"]-events[x["event_id"]]["time_s"] for x in alerts]
    result = dict(kind="summary", run_id=run, case=path.stem, mode=mode,
                  missed=len(expected-set(hits)), false_positive=len(set(hits)-expected),
                  duplicates=len(hits)-len(set(hits)), late=sum(t>=30 for t in delays),
                  max_delay_s=max(delays,default=None))
    result["passed"] = not any(result[k] for k in ("missed","false_positive","duplicates","late"))
    out = ROOT/"results"/f"{path.stem}-{mode}-{run}.jsonl"
    out.parent.mkdir(exist_ok=True)
    with out.open("x",encoding="utf8") as f:
        for row in sorted(events+alerts,key=lambda x:x["time_s"])+[result]:
            print(json.dumps(row),file=f)
    print(out, result)
    return result

if __name__ == "__main__":
    files = sorted((ROOT/"cases").glob("PB-*.yaml"))
    parser = argparse.ArgumentParser()
    parser.add_argument("case",choices=["all"]+[p.stem for p in files])
    parser.add_argument("--mode",choices=["normal","missed","late"],default="normal")
    args = parser.parse_args()
    results = [replay(p,args.mode) for p in files if args.case in ("all",p.stem)]
    raise SystemExit(0 if results and all(r["passed"] for r in results) else 1)
