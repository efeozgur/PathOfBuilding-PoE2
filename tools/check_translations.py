#!/usr/bin/env python3
"""Translation coverage check for the Turkish UI layer (fork-only tool, stdlib only).

The translation layer matches English text EXACTLY, so when upstream changes a string the
matching dictionary entry silently stops working. This script finds both directions:

  * dead keys    - dictionary keys whose English text is no longer in the source
  * new strings  - strings in the source/data that have no dictionary entry yet

Strings that are intentionally left in English (pure game terms, ...) are stored in
tools/translation_baseline.json and not reported again. Refresh it with --update-baseline
once you have reviewed a report.

Usage (from anywhere):
    python tools/check_translations.py                 # text report
    python tools/check_translations.py --markdown      # same, as Markdown (for an issue)
    python tools/check_translations.py --update-baseline
    python tools/check_translations.py --strict        # exit code 1 if anything is stale/new
    python tools/check_translations.py --since REF     # also list UI strings added to the code since REF
"""
import argparse
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
LOC = SRC / "Locales"
BASELINE = Path(__file__).resolve().parent / "translation_baseline.json"

COLOUR = re.compile(r"\^x[0-9A-Fa-f]{6}|\^\d")
NUM = re.compile(r"\d+(?:\.\d+)?")
KEY_RE = re.compile(r'\[\s*"((?:[^"\\]|\\.)*)"\s*\]\s*=')
LONG_KEY_RE = re.compile(r"\[\s*\[\[(.*?)\]\]\s*\]\s*=", re.S)
HAS_WORDS = re.compile(r"[A-Za-z]{3,}")


def read(path):
    return Path(path).read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def strip_colour(text):
    return COLOUR.sub("", text)


def dict_keys(name):
    """Raw (still Lua-escaped) keys of a dictionary file in src/Locales."""
    text = read(LOC / name)
    return set(KEY_RE.findall(text)) | set(LONG_KEY_RE.findall(text))


def lua_unescape(raw):
    return re.sub(r'\\(["\\])', r"\1", raw)


def source_unescape(raw):
    """Lua source literal -> runtime string (handles \\n, \\" and \\\\)."""
    return re.sub(r'\\(["\\n])', lambda m: "\n" if m.group(1) == "n" else m.group(1), raw)


def template(segment):
    n = 0

    def sub(_m):
        nonlocal n
        n += 1
        return "{%d}" % n

    return NUM.sub(sub, strip_colour(segment)).strip()


# --------------------------------------------------------------------------- source corpus

def ui_corpus():
    files = [p for p in glob.glob(str(SRC / "*.lua"))]
    files += glob.glob(str(SRC / "Classes" / "*.lua"))
    files += glob.glob(str(SRC / "Modules" / "*.lua"))
    return "\n".join(read(p) for p in files)


def present(key, corpus):
    """True when the dictionary key still occurs in the source (raw or unescaped form)."""
    variants = {key, key.replace("\\n", "\n"), key.replace('\\"', '"'), lua_unescape(key)}
    return any(v and v in corpus for v in variants)


# --------------------------------------------------------------------------- extractors

def config_strings():
    text = read(SRC / "Modules" / "ConfigOptions.lua")
    out = set()
    for kind, raw in re.findall(r'\b(label|tooltip)\s*=\s*"((?:[^"\\]|\\.)*)"', text):
        parts = raw.split("\\n") if kind == "tooltip" else [raw]
        for part in parts:
            if HAS_WORDS.search(strip_colour(part)):
                out.add(part)
    return out


def calc_keys():
    """Section titles and 'Section|Row label' keys from CalcSections.lua."""
    sub_re = re.compile(r'label\s*=\s*"((?:[^"\\]|\\.)*)"\s*,\s*data\s*=\s*\{')
    row_re = re.compile(r'^\t\{\s*label\s*=\s*"((?:[^"\\]|\\.)*)"')
    titles, rows, current = set(), set(), None
    for line in read(SRC / "Modules" / "CalcSections.lua").splitlines():
        m = sub_re.search(line)
        if m:
            current = strip_colour(m.group(1))
            titles.add(current)
            continue
        m = row_re.match(line)
        if m and current is not None:
            rows.add(current + "|" + strip_colour(m.group(1)))
    return titles | rows


def sidebar_labels():
    text = read(SRC / "Modules" / "BuildDisplayStats.lua")
    out = set()
    for m in re.finditer(r"\{[^{}]*?\blabel\s*=\s*\"((?:[^\"\\]|\\.)*)\"[^{}]*\}", text):
        label = strip_colour(m.group(1))
        if HAS_WORDS.search(label):
            out.add(label)
    return out


def tree_templates():
    templates = set()
    for path in sorted(glob.glob(str(SRC / "TreeData" / "*" / "tree.lua"))):
        text = read(path)
        for block in re.finditer(r"stats=\{(.*?)\n\t*\}", text, re.S):
            for raw in re.findall(r'"((?:[^"\\]|\\.)*)"', block.group(1)):
                for segment in source_unescape(raw).split("\n"):
                    t = template(segment)
                    if HAS_WORDS.search(t):
                        templates.add(t)
    return templates


def new_ui_strings(since):
    """UI string literals ADDED to the code since `since` (e.g. by an upstream merge) that no
    dictionary translates. Only the lines that actually changed are looked at, so this also
    finds new labels, buttons and messages in files the other checks do not cover."""
    import subprocess

    diff = subprocess.run(
        ["git", "diff", "-U0", since, "HEAD", "--", "src/Classes", "src/Modules/Build.lua",
         "src/Modules/Main.lua", "src/Modules/BuildList.lua"],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).stdout
    known = read(LOC / "tr.lua") + "\n" + read(LOC / "tr_config.lua")
    found = {}
    for line in diff.splitlines():
        if not line.startswith("+") or line.startswith("+++"):
            continue
        code = line[1:]
        if code.strip().startswith("--"):
            continue
        for raw in re.findall(r'"((?:[^"\\]|\\.)*)"', code):
            plain = strip_colour(raw).strip()
            if len(plain) < 4 or not re.search(r"[A-Za-z]", plain) or not plain[:1].isupper():
                continue
            if re.fullmatch(r"[A-Z_ ]+", plain):  # engine keywords: anchors, fonts, key names
                continue
            if " " not in plain and not plain.endswith(":"):
                continue
            if raw in known or plain in known or plain.rstrip(": ") in known:
                continue
            found[raw] = True
    return sorted(found)


# --------------------------------------------------------------------------- report

def build_report():
    corpus = ui_corpus()
    config_src = read(SRC / "Modules" / "ConfigOptions.lua")

    ui_keys = dict_keys("tr.lua")
    cfg_keys = dict_keys("tr_config.lua")
    help_keys = dict_keys("tr_help.lua")
    side_keys = dict_keys("tr_help_side.lua")
    tree_keys = {lua_unescape(k) for k in dict_keys("tr_tree.lua")}

    cfg_src = config_strings()
    calc_src = calc_keys()
    side_src = sidebar_labels()
    tree_src = tree_templates()

    dead = {
        "tr.lua (UI text)": sorted(k for k in ui_keys if not present(k, corpus)),
        "tr_config.lua (Configuration)": sorted(k for k in cfg_keys if not present(k, config_src)),
        "tr_help.lua (Calcs hover help)": sorted(k for k in help_keys if k not in calc_src),
        "tr_help_side.lua (sidebar help)": sorted(k for k in side_keys if k not in side_src),
        "tr_tree.lua (passive tree mods)": sorted(k for k in tree_keys if k not in tree_src),
    }
    new = {
        "Configuration options": sorted(s for s in cfg_src if s not in cfg_keys and s not in ui_keys),
        "Calcs sections and rows": sorted(k for k in calc_src if k not in help_keys),
        "Sidebar stats": sorted(k for k in side_src if k not in side_keys),
        "Passive tree mods": sorted(t for t in tree_src if t not in tree_keys),
    }
    return dead, new


def load_baseline():
    if BASELINE.exists():
        return json.loads(BASELINE.read_text(encoding="utf-8"))
    return {}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--markdown", action="store_true", help="print a Markdown report")
    ap.add_argument("--update-baseline", action="store_true", help="accept all currently untranslated strings")
    ap.add_argument("--strict", action="store_true", help="exit with 1 if there are dead keys or new strings")
    ap.add_argument("--limit", type=int, default=25, help="max lines listed per category")
    ap.add_argument("--since", metavar="REF",
                    help="also list UI strings added to the code since this git ref (e.g. before a merge)")
    args = ap.parse_args()

    dead, new = build_report()
    if args.since:
        new["New UI strings in changed code"] = new_ui_strings(args.since)

    if args.update_baseline:
        # "ignoreDead" holds keys that cannot be matched by a plain text search (the source builds
        # the string with concatenation or a format string), "untranslated" the strings that are
        # intentionally left in English. Review a report before accepting it.
        previous = load_baseline()
        ui_found = new.pop("New UI strings in changed code", None)
        data = {
            "ignoreDead": sorted({k for items in dead.values() for k in items}),
            "untranslated": {k: v for k, v in new.items()},
            # accepted UI strings from diffs (only changes when --since is given)
            "ignoreUi": sorted(set(previous.get("ignoreUi", [])) | set(ui_found or [])),
        }
        BASELINE.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("baseline updated:", len(data["ignoreDead"]), "ignored dead keys,",
              {k: len(v) for k, v in new.items()})
        return 0

    baseline = load_baseline()
    ignore_dead = set(baseline.get("ignoreDead", []))
    dead = {cat: [k for k in items if k not in ignore_dead] for cat, items in dead.items()}
    untranslated = baseline.get("untranslated", {})
    new = {cat: [s for s in items if s not in set(untranslated.get(cat, []))] for cat, items in new.items()}
    # UI strings found in a diff are checked against a separate ignore list (slot names, errors...)
    ignore_ui = set(baseline.get("ignoreUi", []))
    if "New UI strings in changed code" in new:
        new["New UI strings in changed code"] = [s for s in new["New UI strings in changed code"] if s not in ignore_ui]

    total_dead = sum(len(v) for v in dead.values())
    total_new = sum(len(v) for v in new.values())

    h2 = "## " if args.markdown else "== "
    bullet = "- `{}`" if args.markdown else "  {}"
    out = []
    out.append(("# Translation coverage report\n" if args.markdown else "Translation coverage report\n"))
    out.append(f"{h2}Dead keys (English text no longer in the source): {total_dead}")
    out.append("These entries no longer match anything; the text is shown in English until they are updated.\n")
    for cat, items in dead.items():
        if items:
            out.append(f"{h2}{cat}: {len(items)}")
            out.extend(bullet.format(i.replace("\n", "\\n")[:140]) for i in items[: args.limit])
            if len(items) > args.limit:
                out.append(f"  ... and {len(items) - args.limit} more")
            out.append("")
    out.append(f"{h2}New untranslated strings (not in the baseline): {total_new}\n")
    for cat, items in new.items():
        if items:
            out.append(f"{h2}{cat}: {len(items)}")
            out.extend(bullet.format(i.replace("\n", "\\n")[:140]) for i in items[: args.limit])
            if len(items) > args.limit:
                out.append(f"  ... and {len(items) - args.limit} more")
            out.append("")
    if total_dead == 0 and total_new == 0:
        out.append("Everything that was translated is still current, and nothing new is missing.")
    print("\n".join(out))
    return 1 if args.strict and (total_dead or total_new) else 0


if __name__ == "__main__":
    sys.exit(main())
