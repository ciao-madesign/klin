#!/usr/bin/env python3
"""Level B (ADR 0011): the visible text says Klin, not Firefox or Mozilla.

Used by brand-package.py on the unpacked omni.ja trees. Works on the en-US locale files
(.ftl, .properties, .dtd) and on the offline error-help pages. Only the TEXT of a string is changed:
keys, placeables ({ ... }), %S, URLs and data-l10n-* attributes are left alone.

Not changed on purpose (they stay in the scan allowlist, each with its reason):
- licence texts and copyright lines (the law asks to keep them);
- names of other Mozilla products and of Firefox for Android: a statement about another product stays true;
- policy and preference names (identifiers, not shown).
A rewritten sentence must stay TRUE: when Klin does not do what Firefox does, the sentence is cut, not renamed.
"""
import pathlib, re

# Sentences that would become false or empty if only the name changed. Applied first, in order.
PHRASES = [
    (r",? backed by the Mozilla Foundation", ""),
    (r"is backed by the non-profit Mozilla, which administers a completely open certificate authority \(CA\) store",
     "uses an open certificate authority (CA) store"),
    (r"the Mozilla CA store", "its built-in CA store"),
    (r"violat(es|ing) Mozilla(’|')s policies", r"violat\1 the add-on policies"),
    (r"not recognized by Mozilla", "not recognized by Klin"),
    (r"(?:option )?to report the error to Mozilla", "to report the error"),
    (r"Retrieve suggestions from Mozilla as you type", "Retrieve suggestions from your search engine as you type"),
    (r"Mozilla Location Service Key", "Location Service Key"),
    (r"data Mozilla receives via Telemetry", "data received via Telemetry"),
    (r"Mozilla Foundation", "Klin Project"),
    (r"Mozilla Developer Network", "MDN"),
    (r"Mozilla Firefox", "Klin"),
]
# Strings about other products or kept on purpose: the whole key is skipped.
KEEP_KEYS = {"sync-mobile-promo", "about-debugging-browser-version-too-old-fennec",
             "about-debugging-setup-usb-step-enable-debug-firefox2", "ManufacturerID", "process-type-privilegedmozilla"}
KEEP_FILES = ("brandings.ftl", "appExtensionFields.ftl", "default-bookmarks.ftl", "aboutMozilla.ftl",
              "policies-descriptions.ftl", "license.html", "viewer.html")
PROTECT = re.compile(r"\{[^}]*\}|https?://\S+|%\d?\$?S|data-l10n-[a-z-]+=\"[^\"]*\"|href=\"[^\"]*\"|chrome://\S+|about:\S+")
KEY = re.compile(r"^(\s*)(-?[A-Za-z0-9_.-]+)(\s*=\s*)(.*)$")
WORD = re.compile(r"Firefox|Mozilla")

def say_klin(text):
    for pat, rep in PHRASES:
        text = re.sub(pat, rep, text)
    parts, last = [], 0
    for m in PROTECT.finditer(text):
        parts.append(WORD.sub("Klin", text[last:m.start()]))
        parts.append(m.group(0))
        last = m.end()
    parts.append(WORD.sub("Klin", text[last:]))
    return "".join(parts)

def rewrite_lines(text, sep):
    out, skip = [], False
    for line in text.split("\n"):
        s = line.lstrip()
        if s.startswith(("#", "<!--", "*", "//")):
            out.append(line)
            continue
        m = KEY.match(line)
        if m and not line.startswith(" ") and not s.startswith("."):
            skip = m.group(2) in KEEP_KEYS      # a new message starts here
        if skip:
            out.append(line)
        elif m and sep:
            out.append(m.group(1) + m.group(2) + m.group(3) + say_klin(m.group(4)))
        else:
            out.append(say_klin(line))
    return "\n".join(out)

# Pages that only advertise Mozilla are replaced, not renamed.
EMPTY_BOOKMARKS = """<!DOCTYPE NETSCAPE-Bookmark-file-1>
<html><head><meta charset="UTF-8"><title>Bookmarks</title></head>
<body><h1>Bookmarks</h1><dl><p></dl></body></html>
"""
EMPTY_PAGE = '<!doctype html>\n<html><head><meta charset="utf-8"><title>Klin</title></head><body></body></html>\n'
REPLACE = {"default-bookmarks.html": EMPTY_BOOKMARKS, "mozilla.html": EMPTY_PAGE}  # about:mozilla shows an empty page
REMOVE = ("default-bookmarks.ftl", "aboutMozilla.ftl")  # strings of those two pages: no longer used

def replace_pages(root):
    n = 0
    for f in list(root.rglob("*")):
        if f.is_file() and f.name in REMOVE:
            f.unlink(); n += 1
        elif f.is_file() and f.name in REPLACE and "content" in f.as_posix():
            f.write_text(REPLACE[f.name], encoding="utf-8"); n += 1
    return n

def rewrite_tree(root):
    root = pathlib.Path(root)
    n = replace_pages(root)
    for f in root.rglob("*"):
        if not f.is_file() or f.name in KEEP_FILES:
            continue
        rel = f.relative_to(root).as_posix()
        if f.suffix in (".ftl", ".properties", ".dtd") and "en-US" in rel:
            sep = f.suffix != ".dtd"
        elif "neterror/supportpages" in rel or f.name == "buildconfig.html":
            sep = False
        else:
            continue
        old = f.read_text(encoding="utf-8")
        new = rewrite_lines(old, sep)
        if new != old:
            f.write_text(new, encoding="utf-8")
            n += 1
    return n
