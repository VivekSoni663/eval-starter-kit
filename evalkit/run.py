import argparse
import json
import os
from collections import defaultdict

from .scoring import score_case


def load_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def evaluate(cases, outputs):
    by_id = {o["id"]: o["output"] for o in outputs}
    results, seg = [], defaultdict(list)
    for case in cases:
        s = score_case(case, by_id.get(case["id"]))
        results.append({"id": case["id"], "segment": case.get("segment", "all"), "score": s})
        seg[case.get("segment", "all")].append(s)
    overall = sum(r["score"] for r in results) / len(results) if results else 0.0
    return {"overall": overall,
            "segments": {k: sum(v) / len(v) for k, v in seg.items()},
            "cases": results}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--test-set", required=True)
    p.add_argument("--outputs", required=True)
    p.add_argument("--run-name", required=True)
    p.add_argument("--runs-dir", default="runs")
    a = p.parse_args()
    report = evaluate(load_jsonl(a.test_set), load_jsonl(a.outputs))
    os.makedirs(a.runs_dir, exist_ok=True)
    with open(os.path.join(a.runs_dir, f"{a.run_name}.json"), "w") as f:
        json.dump(report, f, indent=2)
    print(f"{a.run_name}: overall {report['overall']:.2f}")
    for k, v in sorted(report["segments"].items()):
        print(f"  {k}: {v:.2f}")


if __name__ == "__main__":
    main()
