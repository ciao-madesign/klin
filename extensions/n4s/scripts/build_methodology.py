#!/usr/bin/env python3
"""Generate methodology.html from data/values.json (same data the code will use)."""
import json, os, html
root = os.path.join(os.path.dirname(__file__), "..")
d = json.load(open(os.path.join(root, "data", "values.json"), encoding="utf-8"))
e = lambda x: html.escape(str(x))
def num(x): return "n/d" if x is None else e(x)
out = ["<!doctype html><html lang=en><meta charset=utf-8><title>N4S – Methodology</title>",
       "<style>body{font:16px/1.5 system-ui;max-width:60rem;margin:2rem auto;padding:0 1rem}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;padding:.4rem;vertical-align:top;text-align:left}.tv{background:#fff3cd}</style>",
       "<h1>N4S – How values are estimated</h1>",
       f"<p>Data updated {e(d['updated'])}. {e(d['notes'])}</p>",
       "<h2>Three measures, never added together</h2><ul>"]
for k, m in d["measures"].items():
    out.append(f"<li><b>{e(k)}</b>: {e(m['question'])} <i>{e(m['wording'])}</i></li>")
out.append("</ul><h2>Values</h2><table><tr><th>Id<th>Applies to<th>Unit / region<th>Min<th>Mid<th>Max<th>Reliability<th>Status<th>Sources<th>Method")
for v in d["values"]:
    src = ", ".join(f"<a href='{e(d['sources'][s]['url'])}'>{e(d['sources'][s]['title'])}</a> ({e(d['sources'][s]['year'])}; {e(d['sources'][s]['checked'])})" for s in v["sources"])
    x = v["value"]
    out.append(f"<tr class={'tv' if v['status']!='sourced' else ''}><td>{e(v['id'])}<td>{e(v['applies_to'])}<td>{e(v['unit'])}; {e(v['region'])}<td>{num(x['min'])}<td>{num(x['mid'])}<td>{num(x['max'])}<td>{e(v['reliability'])}<td>{e(v['status'])}<td>{src}<td>{e(v['method'])}")
out.append("</table><h2>Not yet available</h2><ul>" + "".join(f"<li>{e(m)}</li>" for m in d["missing"]) + "</ul>")
out.append("<h2>Limits</h2><p>One person's data alone is worth little on the market; the value comes from being combined with millions of others. These are estimates of what data is worth to others, not money the user can get.</p>")
open(os.path.join(root, "methodology.html"), "w", encoding="utf-8").write("".join(out))
print("written methodology.html")
