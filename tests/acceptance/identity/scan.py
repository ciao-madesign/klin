#!/usr/bin/env python3
"""Count Firefox/Mozilla traces in a Klin package (or a stock Firefox, as a baseline).

Usage: scan.py PACKAGE_DIR [--allowlist FILE] [--show N]

Looks in plain files and inside zip-like archives (omni.ja, .jar, .xpi), text only.
A hit is allowed if its path matches a glob in the allowlist (one `glob  # reason` per line).
Exit code 1 if any hit is not allowed. Reports what it did and did not read.
"""
import fnmatch, os, re, sys, zipfile

WORD = re.compile(rb"firefox|mozilla", re.I)
ARCHIVES = (".ja", ".jar", ".xpi", ".zip")
SKIP_BIN = (".png", ".ico", ".gif", ".jpg", ".woff", ".woff2", ".ttf", ".otf", ".dll", ".exe", ".so", ".dat", ".bin")

def load_allow(path):
    out = []
    if path and os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            line = line.split("#")[0].strip()
            if line:
                out.append(line)
    return out

def allowed(name, allow):
    return any(fnmatch.fnmatch(name, g) for g in allow)

def scan_bytes(name, data, hits):
    n = len(WORD.findall(data))
    if n:
        hits[name] = hits.get(name, 0) + n

def scan_zip(label, zf, hits, skipped):
    for info in zf.infolist():
        if info.is_dir():
            continue
        name = f"{label}!/{info.filename}"
        low = info.filename.lower()
        if low.endswith(SKIP_BIN):
            skipped[0] += 1
            continue
        try:
            data = zf.read(info)
        except Exception:
            skipped[0] += 1
            continue
        if low.endswith(ARCHIVES):
            try:
                import io
                scan_zip(name, zipfile.ZipFile(io.BytesIO(data)), hits, skipped)
            except Exception:
                skipped[0] += 1
            continue
        scan_bytes(name, data, hits)

def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__); return 2
    root = args[0]
    allow = load_allow(args[args.index("--allowlist") + 1]) if "--allowlist" in args else []
    show = int(args[args.index("--show") + 1]) if "--show" in args else 20
    hits, skipped = {}, [0]
    for d, _, files in os.walk(root):
        for f in files:
            p = os.path.join(d, f)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            low = f.lower()
            if low.endswith(SKIP_BIN):
                skipped[0] += 1
                continue
            try:
                if low.endswith(ARCHIVES) and zipfile.is_zipfile(p):
                    scan_zip(rel, zipfile.ZipFile(p), hits, skipped)
                else:
                    scan_bytes(rel, open(p, "rb").read(), hits)
            except Exception:
                skipped[0] += 1
    bad = {k: v for k, v in hits.items() if not allowed(k, allow)}
    print(f"files with a trace: {len(hits)}  (not allowed: {len(bad)}, hits: {sum(bad.values())})")
    print(f"skipped (binary or unreadable): {skipped[0]}. Binary executables are not scanned: check their names and resources by hand.")
    for k, v in sorted(bad.items(), key=lambda x: -x[1])[:show]:
        print(f"  {v:5d}  {k}")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
