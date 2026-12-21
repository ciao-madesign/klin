"""Prepare an unpacked Firefox release source for a Klin test build (ADR 0012).

Usage: python3 prepare-source.py <firefox-source-folder>

Copies browser/branding/unofficial to browser/branding/klin, sets the names to Klin,
and copies the mozconfig next to it. Icons stay the unofficial ones for this test.
Changes nothing else in the source.
"""
import pathlib, shutil, sys

def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = pathlib.Path(sys.argv[1]).resolve()
    unofficial = src / "browser/branding/unofficial"
    if not unofficial.is_dir():
        sys.exit(f"Not a Firefox source folder: {src}")
    klin = src / "browser/branding/klin"
    if klin.exists():
        shutil.rmtree(klin)
    shutil.copytree(unofficial, klin)

    edits = {
        "configure.sh": [("MOZ_APP_DISPLAYNAME=Nightly", "MOZ_APP_DISPLAYNAME=Klin"),
                         ("MOZ_MACBUNDLE_ID=nightlyunofficial", "MOZ_MACBUNDLE_ID=klin")],
        "locales/en-US/brand.ftl": [("= Nightly", "= Klin"),
                                    ("-brand-product-name = Firefox", "-brand-product-name = Klin"),
                                    ("-vendor-short-name = Mozilla", "-vendor-short-name = Klin")],
        "locales/en-US/brand.properties": [("Nightly", "Klin")],
    }
    for name, pairs in edits.items():
        f = klin / name
        text = f.read_text(encoding="utf-8")
        for old, new in pairs:
            if old not in text:
                print(f"warning: '{old}' not found in {name}")
            text = text.replace(old, new)
        f.write_text(text, encoding="utf-8")

    shutil.copy(pathlib.Path(__file__).with_name("mozconfig"), src / "mozconfig")
    print("Ready. Next: ./mach bootstrap, then ./mach build")

if __name__ == "__main__":
    main()
