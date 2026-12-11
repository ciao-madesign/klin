# n4s

N4S – Not 4 Sale (proposal P45): which personal data leaves the browser, who receives it, what it is worth to them, and how to take it back. Local only; sells nothing and sends nothing to Klin.

Status: **step 0 started (11 Dec 2026): table skeleton and 5 values, 3 sourced from the Duke broker study.** No browser code. Proposal, steps and open decisions: [`docs/proposals/n4s.md`](../../docs/proposals/n4s.md).

First step (step 0): the value table (`data/values.json`, same format as Greenweb's coefficients: `min/mid/max`, source, reliability, `status`) and its methodology page. No number is added without a checked source.

Home network spin-off: **N4S Box** (P46), code in [`ciao-madesign/n4s`](https://github.com/ciao-madesign/n4s), proposal in [`docs/proposals/n4s-box.md`](../../docs/proposals/n4s-box.md). The extension and the Box share the ledger format, the value table and the recipient cards; this repository is their source.

## Step 0 files
- `data/values.json`: the value table (Greenweb format). Today 5 values: 3 `sourced` (Duke study), 2 `to_verify` (Meta and survey; primary pages not opened). Lists what is missing.
- `scripts/check_values.py`: checks the rules (source required, ordered ranges, no `sourced` without an opened source).
- `scripts/build_methodology.py`: generates `methodology.html` from the same file.

Run: `python3 -I extensions/n4s/scripts/check_values.py && python3 -I extensions/n4s/scripts/build_methodology.py`
