#!/usr/bin/env python3
"""Check data/values.json against N4S rules. Usage: check_values.py [path]"""
import json, sys, os

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "data", "values.json")
d = json.load(open(path, encoding="utf-8"))
errs = []
STATUS = {"sourced", "to_verify", "assumption"}
REL = {"low", "medium", "high"}
for v in d["values"]:
    i = v.get("id", "?")
    if v.get("measure") not in d["measures"]: errs.append(f"{i}: unknown measure")
    if v.get("status") not in STATUS: errs.append(f"{i}: bad status")
    if v.get("reliability") not in REL: errs.append(f"{i}: bad reliability")
    if not v.get("sources"): errs.append(f"{i}: no source (no unsourced number)")
    for s in v.get("sources", []):
        if s not in d["sources"]: errs.append(f"{i}: unknown source {s}")
    for k in v.get("kinds", []):
        if k not in d["kinds"]: errs.append(f"{i}: unknown kind {k}")
    x = v["value"]
    nums = [x[k] for k in ("min", "mid", "max") if x.get(k) is not None]
    if not nums: errs.append(f"{i}: no number")
    if nums != sorted(nums): errs.append(f"{i}: min/mid/max not ordered")
    if v.get("status") == "sourced" and any(s.get("checked", "").startswith(("not opened", "abstract", "citation")) for s in (d["sources"][t] for t in v.get("sources", []))):
        errs.append(f"{i}: status sourced but source not opened")
if errs:
    print("\n".join(errs)); sys.exit(1)
print(f"ok: {len(d['values'])} values, {sum(1 for v in d['values'] if v['status']=='sourced')} sourced")
