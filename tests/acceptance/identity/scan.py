#!/usr/bin/env python3
"""Count Firefox/Mozilla traces in a Klin package (or a stock Firefox, as a baseline).

Usage: scan.py PACKAGE_DIR [--allowlist FILE] [--show N]

Looks in plain files and inside zip-like archives (omni.ja, .jar, .xpi). Executables and libraries are counted apart.
A hit is allowed if its path matches a glob in the allowlist (one `glob  # reason` per line).
Exit code 1 if any hit is not allowed. Reports what it did and did not read.
"""
import fnmatch, os, re, shutil, subprocess, sys, tempfile, zipfile

WORD = re.compile(rb"firefox|mozilla", re.I)
ARCHIVES = (".ja", ".jar", ".xpi", ".zip")
SKIP_BIN = (".png", ".ico", ".gif", ".jpg", ".woff", ".woff2", ".ttf", ".otf", ".dat", ".bin")
CODE = (".dll", ".exe", ".so", ".dylib")  # counted apart: informational, never fails the run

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

STRIP = re.compile(r"\{[^}]*\}|https?://\S+|data-l10n-[a-z-]+=\"[^\"]*\"|chrome://\S+|about:\S+")
KEYPART = re.compile(r"^\s*-?[A-Za-z0-9_.-]+\s*=\s*")

def visible_text(name, data):
    """Only what a person can read: values of strings and text nodes of pages. Keys, comments, tags, code and URLs are dropped."""
    low = name.lower()
    text = data.decode("utf-8", "replace")
    if low.endswith((".ftl", ".properties", ".dtd")):
        out = []
        for line in text.split("\n"):
            if line.lstrip().startswith(("#", "<!--", "*", "//")):
                continue
            out.append(STRIP.sub("", KEYPART.sub("", line, count=1)))
        return "\n".join(out).encode()
    if low.endswith((".html", ".xhtml")):
        text = re.sub(r"(?s)<!--.*?-->|<script.*?</script>|<style.*?</style>|<[^>]+>", " ", text)
        return STRIP.sub("", text).encode()
    return b""

def scan_bytes(name, data, hits):
    n = len(WORD.findall(data))
    if n:
        hits[name] = hits.get(name, 0) + n
    v = len(WORD.findall(visible_text(name, data))) if n else 0
    if v:
        VISIBLE[name] = VISIBLE.get(name, 0) + v

VISIBLE = {}

def open_zip(path_or_bytes, tmp):
    """Python rejects the central directory of omni.ja; fall back to the unzip tool."""
    try:
        return zipfile.ZipFile(path_or_bytes), None
    except Exception:
        if not isinstance(path_or_bytes, str) or not shutil.which("unzip"):
            raise
        d = tempfile.mkdtemp(dir=tmp)
        subprocess.run(["unzip", "-qq", "-o", path_or_bytes, "-d", d], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return None, d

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
    hits, skipped, code = {}, [0], {}
    tmp = tempfile.mkdtemp()
    for d, _, files in os.walk(root):
        for f in files:
            p = os.path.join(d, f)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            low = f.lower()
            if low.endswith(SKIP_BIN):
                skipped[0] += 1
                continue
            try:
                if low.endswith(ARCHIVES):
                    zf, extracted = open_zip(p, tmp)
                    if zf:
                        scan_zip(rel, zf, hits, skipped)
                    elif extracted:
                        for dd, _, ff in os.walk(extracted):
                            for f2 in ff:
                                p2 = os.path.join(dd, f2)
                                if f2.lower().endswith(SKIP_BIN):
                                    skipped[0] += 1
                                    continue
                                scan_bytes(rel + "!/" + os.path.relpath(p2, extracted).replace(os.sep, "/"), open(p2, "rb").read(), hits)
                elif low.endswith(CODE) or "." not in f:
                    scan_bytes(rel, open(p, "rb").read(), code)
                else:
                    scan_bytes(rel, open(p, "rb").read(), hits)
            except Exception:
                skipped[0] += 1
    bad = {k: v for k, v in hits.items() if not allowed(k, allow)}
    print(f"files with a trace: {len(hits)}  (not allowed: {len(bad)}, hits: {sum(bad.values())})")
    print(f"executables and libraries (informational, not a failure): {len(code)} files, {sum(code.values())} hits")
    print(f"skipped (images, fonts, unreadable): {skipped[0]}. Window title, icon and installer pages are not text: check them by hand.")
    shutil.rmtree(tmp, ignore_errors=True)
    vbad = {k: v for k, v in VISIBLE.items() if not allowed(k, allow)}
    print(f"VISIBLE text with the words (what a person can read): {len(VISIBLE)} files, {sum(VISIBLE.values())} hits; not allowed: {len(vbad)} files, {sum(vbad.values())} hits")
    for k, v in sorted(vbad.items(), key=lambda x: -x[1])[:show]:
        print(f"  visible {v:4d}  {k}")
    if "--visible" in args:
        return 1 if vbad else 0
    for k, v in sorted(bad.items(), key=lambda x: -x[1])[:show]:
        print(f"  {v:5d}  {k}")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
