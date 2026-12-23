#!/usr/bin/env python3
"""Build the portable release ZIP of the Turkish fork (stdlib only).

The ZIP is made with `git archive`, so it contains only COMMITTED files: local files such as
API keys, Settings.xml, Builds/ or imgui.ini can never end up in it. The Turkish README is
added as OKU-BENI.md. The result is checked before it is reported.

Usage:
    python tools/make_release.py                 # uses HEAD, release number 1
    python tools/make_release.py --tr 2          # second Turkish release of the same upstream version
    python tools/make_release.py --ref v0.27.0-tr.1
"""
import argparse
import hashlib
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREFIX = "PoB2-TR"
INCLUDE = ["runtime", "src", "manifest.xml", "changelog.txt", "help.txt", "LICENSE.md", "README.md", "Baslat.bat"]
FORBIDDEN = re.compile(r"(\.key$|\.deepseek_key|Settings\.xml$|imgui\.ini$|SimpleGraphic\.cfg$|__pycache__|\.pyc$|/Builds/)",
                       re.I)


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", check=True).stdout.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="HEAD")
    ap.add_argument("--tr", type=int, default=1, help="Turkish release number for this upstream version")
    ap.add_argument("--out", default=str(ROOT / "dist"))
    ap.add_argument("--allow-dirty", action="store_true", help="ignore uncommitted changes (they are NOT included)")
    args = ap.parse_args()

    if not args.allow_dirty and git("status", "--porcelain"):
        print("There are uncommitted changes; the ZIP would not contain them. Commit first "
              "(or pass --allow-dirty).", file=sys.stderr)
        return 1

    manifest = (ROOT / "manifest.xml").read_text(encoding="utf-8")
    version = re.search(r'<Version number="([^"]+)"', manifest).group(1)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / f"{PREFIX}-v{version}-tr.{args.tr}.zip"
    if zip_path.exists():
        zip_path.unlink()

    subprocess.run(["git", "archive", "--format=zip", f"--prefix={PREFIX}/", "-o", str(zip_path), args.ref, *INCLUDE],
                   cwd=ROOT, check=True)

    # Turkish README next to the program (the root README.md is the upstream English one)
    readme = (ROOT / ".github" / "README.md").read_text(encoding="utf-8")
    with zipfile.ZipFile(zip_path, "a", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{PREFIX}/OKU-BENI.md", readme)

    # verification
    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
    bad = [n for n in names if FORBIDDEN.search(n)]
    need = ["runtime/Path{space}of{space}Building-PoE2.exe", "src/Launch.lua", "src/Locales/Locale.lua",
            "src/Locales/tr_tree.lua", "Baslat.bat", "OKU-BENI.md", "help.txt", "changelog.txt"]
    missing = [n for n in need if f"{PREFIX}/{n}" not in names]
    digest = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    print(f"file    : {zip_path}")
    print(f"upstream: {version}   commit: {git('rev-parse', '--short', args.ref)}")
    print(f"entries : {len(names)}   size: {zip_path.stat().st_size / 1048576:.0f} MB")
    print(f"sha256  : {digest}")
    if bad or missing:
        print("PROBLEM - forbidden files:", bad[:5], "| missing files:", missing, file=sys.stderr)
        return 1
    print("checks  : no key/settings/cache files, all required files present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
