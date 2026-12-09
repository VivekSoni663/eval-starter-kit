import argparse
import json
import os
import sys


def load(runs_dir, name):
    with open(os.path.join(runs_dir, f"{name}.json")) as f:
        return json.load(f)


def compare(base, cand, tolerance):
    lines = [f"overall: {base['overall']:.2f} -> {cand['overall']:.2f} ({cand['overall'] - base['overall']:+.2f})"]
    regressed = cand["overall"] < base["overall"] - tolerance
    for seg in sorted(set(base["segments"]) | set(cand["segments"])):
        b, c = base["segments"].get(seg, 0.0), cand["segments"].get(seg, 0.0)
        flag = ""
        if c < b - tolerance:
            flag, regressed = "  REGRESSION", True
        lines.append(f"  {seg}: {b:.2f} -> {c:.2f} ({c - b:+.2f}){flag}")
    return lines, regressed


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--baseline", required=True)
    p.add_argument("--candidate", required=True)
    p.add_argument("--runs-dir", default="runs")
    p.add_argument("--tolerance", type=float, default=0.02)
    a = p.parse_args()
    lines, regressed = compare(load(a.runs_dir, a.baseline), load(a.runs_dir, a.candidate), a.tolerance)
    print("\n".join(lines))
    sys.exit(1 if regressed else 0)


if __name__ == "__main__":
    main()
