#!/usr/bin/env python3
"""Level A branding of an unpacked Firefox folder (ADR 0011): Klin's name in the interface strings,
the main program renamed (klin.exe on Windows), the same name in application.ini.

    python build/brand-package.py FIREFOX_DIR

Changes (in the folder you give, so use a copy):
- browser/omni.ja: brand.properties and brand.ftl say Klin / Klin Project (the window title, About, menus use these).
  The logo and icon images there are replaced with branding/icons (run build/make-icons.py first). The archive is rewritten as a normal zip (Firefox reads it fine; tested on Linux).
- firefox(.exe) -> klin(.exe); on Windows also removes private_browsing.exe's Firefox name only by renaming (see TODO).
- application.ini: Name, RemotingName, Vendor.
NOT done here (needs the Windows package, see docs/proposals/native-identity.md): the icon inside the .exe,
installer, shortcuts, the logo images in omni.ja, 
"""
import importlib.util, os, pathlib, re, shutil, subprocess, sys, tempfile, zipfile

_spec = importlib.util.spec_from_file_location("brand_strings", pathlib.Path(__file__).with_name("brand-strings.py"))
brand_strings = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(brand_strings)

PROPS = "brandShorterName=Klin\nbrandShortName=Klin\nbrandFullName=Klin\n"
FTL = ("-brand-shorter-name = Klin\n-brand-short-name = Klin\n-brand-shortcut-name = Klin\n"
       "-brand-full-name = Klin\n-brand-product-name = Klin\n-vendor-short-name = Klin Project\n"
       "trademarkInfo = Klin is free software.\n")
FILES = {"chrome/en-US/locale/branding/brand.properties": PROPS,
         "localization/en-US/branding/brand.ftl": FTL}

ROOT = pathlib.Path(__file__).resolve().parents[1]
B = "chrome/browser/content/branding/"
# omni.ja file -> Klin file (made by build/make-icons.py; wordmarks use the logo until Klin has one)
IMAGES = {B + "icon%d.png" % n: "branding/icons/icon%d.png" % n for n in (16, 32, 48, 64, 128)}
IMAGES.update({B + "about-logo.png": "branding/icons/about-logo.png", B + "about-logo@2x.png": "branding/icons/about-logo@2x.png",
               B + "about-logo-private.png": "branding/icons/about-logo.png", B + "about-logo-private@2x.png": "branding/icons/about-logo@2x.png",
               B + "document.ico": "branding/icons/klin.ico", B + "about-logo.svg": "branding/klin-logo.svg",
               B + "about-wordmark.svg": "branding/klin-wordmark.svg", B + "firefox-wordmark.svg": "branding/klin-wordmark.svg"})
# other places that draw the Firefox logo (start page, first-start splash, sidebar, window icon in about pages)
for _name in ("chrome/browser/content/activity-stream/data/content/assets/splash-logo.svg",
              "chrome/browser/builtin-addons/newtab/data/data/content/assets/firefox.svg",
              "chrome/browser/skin/classic/browser/window-firefox.svg", "chrome/browser/skin/classic/browser/sidebar/firefox.svg",
              "chrome/browser/content/browser/logos/share-firefox.svg"):
    IMAGES["" + _name] = "branding/klin-logo.svg"

def extract(omni, dest):
    """Unpack omni.ja. Python's zipfile rejects its prefix and Windows has no unzip, so read the zip by hand."""
    import struct, zlib
    data = pathlib.Path(omni).read_bytes()
    eocd = data.rfind(b"PK\x05\x06")
    if eocd < 0:
        sys.exit("%s is not a zip file" % omni)
    n, cd_size, cd_off = struct.unpack("<10xHII", data[eocd:eocd + 20])
    base = 0  # omni.ja keeps its central directory at the front and uses absolute offsets
    pos = base + cd_off
    for _ in range(n):
        (sig, _v, _w, _flags, method, _t, _d, _crc, csize, usize, nlen, xlen, clen, _disk, _ia, _ea, loff) = \
            struct.unpack("<IHHHHHHIIIHHHHHII", data[pos:pos + 46])
        name = data[pos + 46:pos + 46 + nlen].decode("utf-8")
        pos += 46 + nlen + xlen + clen
        if name.endswith("/"):
            continue
        lo = base + loff
        lnlen, lxlen = struct.unpack("<HH", data[lo + 26:lo + 30])
        raw = data[lo + 30 + lnlen + lxlen:lo + 30 + lnlen + lxlen + csize]
        body = raw if method == 0 else zlib.decompress(raw, -15)
        target = pathlib.Path(dest) / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(body)

def repack(omni, main=True):
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="klin-omni-"))
    # omni.ja has a prefix that Python's zipfile rejects; unzip copes with it
    extract(omni, tmp)
    for name, text in (FILES.items() if main else ()):
        f = tmp / name
        if not f.exists():
            sys.exit("missing %s in %s: not Firefox 160/161 en-US?" % (name, omni))
        f.write_text(text)
    for name, src in (IMAGES.items() if main else ()):
        if (tmp / name).exists():
            shutil.copy(ROOT / src, tmp / name)
    changed = brand_strings.rewrite_tree(tmp)  # level B: the visible text (after brand.ftl, which stays as written above)
    print("  %s: %d text files rewritten" % (omni.name, changed))
    out = omni.with_suffix(".new")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(tmp.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(tmp).as_posix())
    out.replace(omni)
    shutil.rmtree(tmp)

RCEDIT_URL = "https://github.com/electron/rcedit/releases/download/v2.0.0/rcedit-x64.exe"
RCEDIT_SHA256 = "3e7801db1a5edbec91b49a24a094aad776cb4515488ea5a4ca2289c400eade2a"  # computed on download 11 Dec 2026, not from a publisher checksum

def set_exe_identity(exe):
    """Windows only: icon and version info inside klin.exe (rcedit, MIT, downloaded at build time only, sha256 pinned)."""
    import hashlib, urllib.request
    tool = ROOT / "build" / ".cache" / "rcedit-x64.exe"
    tool.parent.mkdir(exist_ok=True)
    if not tool.exists():
        urllib.request.urlretrieve(RCEDIT_URL, tool)
    if hashlib.sha256(tool.read_bytes()).hexdigest() != RCEDIT_SHA256:
        tool.unlink(); sys.exit("FAIL: rcedit sha256 differs from the pin. Nothing changed.")
    cmd = [str(tool), str(exe), "--set-icon", str(ROOT / "branding/icons/klin.ico")]
    for k, v in (("FileDescription", "Klin"), ("ProductName", "Klin"), ("CompanyName", "Klin Project"),
                 ("InternalName", "klin"), ("OriginalFilename", "klin.exe"), ("LegalCopyright", "")):
        cmd += ["--set-version-string", k, v]
    subprocess.run(cmd, check=True)

def main(argv):
    if len(argv) != 2:
        sys.exit(__doc__)
    ff = pathlib.Path(argv[1]).resolve()
    exe = "firefox.exe" if (ff / "firefox.exe").exists() else "firefox"
    if not (ff / exe).exists():
        sys.exit("firefox not found in %s" % ff)
    repack(ff / "browser" / "omni.ja")
    if (ff / "omni.ja").exists():
        repack(ff / "omni.ja", main=False)
    ini = ff / "application.ini"
    if ini.exists():
        t = ini.read_text()
        t = re.sub(r"(?m)^Vendor=.*$", "Vendor=Klin", t)
        t = re.sub(r"(?m)^Name=.*$", "Name=Klin", t)
        t = re.sub(r"(?m)^RemotingName=.*$", "RemotingName=klin", t)
        ini.write_text(t)
    new = "klin.exe" if exe.endswith(".exe") else "klin"
    (ff / exe).rename(ff / new)
    if not exe.endswith(".exe") and (ff / "firefox-bin").exists():  # Linux launcher starts <name>-bin
        (ff / "firefox-bin").rename(ff / "klin-bin")
    if new.endswith(".exe") and os.name == "nt":
        set_exe_identity(ff / new)
    elif new.endswith(".exe"):
        print("NOTE: icon and version info of the .exe are set only when run on Windows.")
    print("Branded: %s -> %s, strings and application.ini updated." % (exe, new))

if __name__ == "__main__":
    main(sys.argv)
