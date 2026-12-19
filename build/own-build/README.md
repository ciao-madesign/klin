# Own build: test on Windows (ADR 0012)

Goal of the test: compile Firefox 160.0 from Mozilla's release source with the name Klin, and measure **how long it takes, how much disk and memory it uses, and whether it works**. Not a release: icons are still the unofficial ones, nothing is signed, no updates.

## Before starting
- **Disk:** about 50 GB free, on an **NTFS** disk (an external disk works if it is NTFS, not exFAT or FAT32; a USB 3 or SSD disk is much faster than USB 2 or a spinning disk). Use a short path, for example `D:\klin-build`.
- **Memory:** 16 GB is enough; close other programs during the build.
- **Antivirus:** add the build folder to the Windows Defender exclusions (Settings → Privacy and security → Windows Security → Virus and threat protection → Manage settings → Exclusions). Without it the build can be twice as slow. Remove the exclusion after the test.
- **Power:** keep the computer plugged in and turn off sleep for the duration.

## Steps
1. **Install MozillaBuild** (Mozilla's build shell for Windows): download `MozillaBuildSetup-Latest.exe` from `https://ftp.mozilla.org/pub/mozilla/libraries/win32/` and install it with the default options (it goes into `C:\mozilla-build`).
2. **Open the build shell:** run `C:\mozilla-build\start-shell.bat`. All the next commands go in that window.
3. **Download and check the source** (replace `/d/klin-build` with your folder; `/d/` means disk D:):
   ```bash
   mkdir -p /d/klin-build && cd /d/klin-build
   curl -O https://archive.mozilla.org/pub/firefox/releases/160.0/source/firefox-160.0.source.tar.xz
   curl -O https://archive.mozilla.org/pub/firefox/releases/160.0/SHA512SUMS
   grep "source/firefox-160.0.source.tar.xz$" SHA512SUMS
   sha512sum firefox-160.0.source.tar.xz
   ```
   The two long codes must be identical. Then unpack (takes some minutes): `tar xf firefox-160.0.source.tar.xz`
4. **Get Klin's two files** (`mozconfig` and `prepare-source.py` from this folder of the Klin repository) into `/d/klin-build`, then:
   ```bash
   python3 prepare-source.py firefox-160.0
   ```
5. **Download the tools:** `cd firefox-160.0` then `./mach bootstrap`. Choose "Firefox for Desktop". It downloads compilers and the Windows tools; it can ask questions, the defaults are fine. If it says Visual Studio is needed, install the free "Build Tools for Visual Studio" with "Desktop development with C++" and run it again.
6. **Build, with the time:**
   ```bash
   date; time ./mach build; date
   ```
   On an older computer this can take several hours. If it stops with an error, copy the last 30 lines.
7. **Try it:** `./mach run` opens Klin. Check the name in the window and in Help → About.

## What to send back
- The processor model and memory (Settings → System → About).
- The `real` time printed at the end of step 6.
- Disk used: the size of the `firefox-160.0` folder (right click → Properties).
- Whether `./mach run` opened, and what name it shows; or the last lines of the error.

## After the test
The folder can be deleted. Remove the antivirus exclusion.
