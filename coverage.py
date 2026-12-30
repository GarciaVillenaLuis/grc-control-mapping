#!/usr/bin/env python3
"""Coverage view over the ISO 27001 / NIST CSF 2.0 / DORA mapping.

Reads data/mapping.csv and reports, per framework, how many mapped controls
touch it — a starting point for gap discussions, not a compliance verdict.
"""
import argparse, csv, json, os, sys
from collections import Counter

def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def summarise(rows):
    return {
        "mapped_controls": len(rows),
        "with_nist_csf": sum(1 for r in rows if r["nist_csf_2_0"].strip()),
        "with_dora": sum(1 for r in rows if r["dora"].strip()),
        "dora_articles": dict(Counter(r["dora"].split("(")[0].strip() for r in rows)),
    }

def main(argv=None):
    p = argparse.ArgumentParser(description="Mapping coverage summary")
    p.add_argument("--mapping", default=os.path.join(os.path.dirname(__file__), "data", "mapping.csv"))
    p.add_argument("--format", choices=["table", "json"], default="table")
    args = p.parse_args(argv)
    summary = summarise(load(args.mapping))
    if args.format == "json":
        print(json.dumps(summary, indent=2))
    else:
        print(f"Mapped ISO 27001 controls: {summary['mapped_controls']}")
        print(f"  with NIST CSF 2.0 mapping: {summary['with_nist_csf']}")
        print(f"  with DORA mapping:         {summary['with_dora']}")
        print("DORA coverage by article area:")
        for area, n in sorted(summary["dora_articles"].items()):
            print(f"  {area}: {n}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
