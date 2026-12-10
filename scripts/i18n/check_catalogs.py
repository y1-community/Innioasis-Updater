#!/usr/bin/env python3
"""Report catalog coverage. Fail only on broken catalogs or token mismatches.

    python3 scripts/i18n/check_catalogs.py
    python3 scripts/i18n/check_catalogs.py --json /tmp/i18n-coverage.json

Coverage (missing keys, and values still identical to English) is printed and
does not fail the run. The process exits 1 when a catalog is not valid JSON,
a catalog value is not a string, or a translated string does not carry the
same placeholders, URLs and markup tokens as its English source.

English source strings are the keys of i18n/strings/en.json. A catalog key is
checked for tokens only when that key is itself the English text (it is in the
source catalog, or it already contains a placeholder, URL or tag). Message ids
seeded from updater-ce-neo (action_unpacking_fmt and similar) are not English
sentences; their braces live in the translation, not in the key, so they are
counted in the catalog but not treated as mismatches.

English variants (en, en-GB, en-US, and the other en-* catalogs) may keep the
source wording. Identical values there are not an untranslated gap.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

SOURCE_PATH = os.path.join(ROOT, "i18n", "strings", "en.json")
CONFIG_PATH = os.path.join(ROOT, "i18n", "config.json")
LOCALES_PATH = os.path.join(ROOT, "i18n", "locales.json")
CATALOG_DIR = os.path.join(ROOT, "i18n", "catalogs")

# printf, not "15% of" or "% of". The conversion character must not continue a word.
PRINTF_RE = re.compile(r"%(?:\([^)]+\)|\d+\$)?[sdifouxXeEgGcr%](?![A-Za-z])")
BRACE_RE = re.compile(r"\{[A-Za-z_][A-Za-z0-9_]*\}|\{[0-9]+\}")
URL_RE = re.compile(r"https?://[^\s<>'\"\])]+")
ANGLE_RE = re.compile(r"<([A-Za-z][^<>]{0,80}?)>")
MASK_LEAK_RE = re.compile(r"\[\[\s*\d+\s*\]\]")

REAL_HTML = frozenset(
    {
        "a", "b", "br", "code", "div", "em", "h1", "h2", "h3", "h4", "h5", "h6",
        "i", "iframe", "img", "kbd", "li", "ol", "p", "pre", "script", "small",
        "span", "strong", "style", "sub", "sup", "table", "td", "th", "tr", "ul",
    }
)

TECHNICAL_RE = re.compile(
    r"^(?:"
    r"v?\d+(?:\.\d+)*(?:[-._][A-Za-z0-9]+)*"
    r"|[A-Za-z0-9]+-v?\d+(?:\.\d+)*(?:[-._][A-Za-z0-9]+)*"
    r"|[A-Z0-9]+(?:[-_.][A-Z0-9]+)+"
    r"|[\w.-]+\.(?:zip|apk|img|bin|tar|gz|md|txt|json|rar|7z|iso)"
    r"|[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"
    r"|[A-Z]{1,3}\d+[A-Za-z]?"
    r"|Type[- ][AB]"
    r"|[\d.,]+\s*(?:[KMGT]B)"
    r")$",
    re.IGNORECASE,
)

CODE_MARKERS = ("<script", "<iframe", "function(", "document.createElement", "<!--")


def load_json(path: str):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def english_variant(code: str) -> bool:
    folded = code.lower().replace("_", "-")
    return folded == "en" or folded.startswith("en-")


def build_term_re(terms: Iterable[str]) -> Optional[re.Pattern]:
    ordered = sorted({term for term in terms if term}, key=len, reverse=True)
    if not ordered:
        return None
    body = "|".join(re.escape(term) for term in ordered)
    return re.compile(rf"(?<![A-Za-z0-9])(?:{body})(?![A-Za-z0-9])")


def intentional_english(text: str, term_re: Optional[re.Pattern]) -> bool:
    """True when keeping the English text is the right translation.

    Product names, file names, URLs, code samples and other identifiers are
    not an untranslated gap. A sentence that merely mentions a product is.
    """
    stripped = text.strip()
    if not stripped:
        return True
    if TECHNICAL_RE.match(stripped):
        return True
    if re.fullmatch(r"https?://\S+", stripped):
        return True
    if any(marker in stripped for marker in CODE_MARKERS):
        return True
    if " " not in stripped and re.fullmatch(r"[A-Za-z0-9_./:#@+\-]{1,80}", stripped):
        return True
    if term_re is not None:
        leftover = term_re.sub(" ", stripped)
        leftover = re.sub(r"[\W\d_]+", "", leftover, flags=re.UNICODE)
        if len(leftover) <= 2:
            return True
    return False


def _angles(text: str) -> Tuple[str, ...]:
    found: List[str] = []
    for match in ANGLE_RE.finditer(text):
        name = match.group(1).split()[0].lower()
        if name in REAL_HTML:
            found.append(name)
        else:
            found.append(match.group(0))
    return tuple(found)


def signature(text: str) -> Tuple:
    """Tokens that a translation must preserve, in comparable form."""
    return (
        tuple(sorted(BRACE_RE.findall(text))),
        tuple(sorted(PRINTF_RE.findall(text))),
        tuple(URL_RE.findall(text)),
        _angles(text),
        tuple(MASK_LEAK_RE.findall(text)),
    )


def key_is_source_text(key: str, source_keys: set) -> bool:
    if key in source_keys:
        return True
    if BRACE_RE.search(key) or URL_RE.search(key) or "<" in key or "http://" in key or "https://" in key:
        return True
    return False


def check_catalog(
    code: str,
    path: str,
    source_keys: Sequence[str],
    source_set: set,
    term_re: Optional[re.Pattern],
) -> dict:
    row = {
        "code": code,
        "path": os.path.relpath(path, ROOT),
        "error": "",
        "catalog_keys": 0,
        "translated": 0,
        "intentional_same": 0,
        "identical_gap": 0,
        "missing": 0,
        "mismatch_count": 0,
        "mismatches": [],
    }
    try:
        data = load_json(path)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        row["error"] = f"invalid JSON: {exc}"
        row["missing"] = len(source_keys)
        return row
    if not isinstance(data, dict) or not isinstance(data.get("strings"), dict):
        row["error"] = "catalog must be a JSON object with a strings object"
        row["missing"] = len(source_keys)
        return row

    strings = data["strings"]
    row["catalog_keys"] = len(strings)
    variant = english_variant(code)

    for key, value in strings.items():
        if not isinstance(key, str) or not isinstance(value, str):
            row["error"] = (
                f"non-string entry {key!r} -> {type(value).__name__}"
            )
            continue
        if value == key or not key_is_source_text(key, source_set):
            continue
        if signature(key) != signature(value):
            row["mismatch_count"] += 1
            if len(row["mismatches"]) < 5:
                row["mismatches"].append(key[:160])

    for key in source_keys:
        value = strings.get(key)
        if not isinstance(value, str) or value == "":
            row["missing"] += 1
            continue
        if value == key:
            if variant or intentional_english(key, term_re):
                row["intentional_same"] += 1
            else:
                row["identical_gap"] += 1
        else:
            row["translated"] += 1
    return row


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", help="Also write the machine-readable report to this path")
    args = parser.parse_args()

    try:
        source = load_json(SOURCE_PATH)["strings"]
    except (OSError, json.JSONDecodeError, KeyError) as exc:
        print(f"source catalog unreadable: {exc}", file=sys.stderr)
        return 1
    source_keys = list(source)
    source_set = set(source_keys)

    try:
        config = load_json(CONFIG_PATH)
    except (OSError, json.JSONDecodeError):
        config = {}
    term_re = build_term_re(config.get("protectedTerms") or [])

    if not os.path.isdir(CATALOG_DIR):
        print(f"missing catalog directory {CATALOG_DIR}", file=sys.stderr)
        return 1

    rows = []
    for name in sorted(os.listdir(CATALOG_DIR)):
        if not name.endswith(".json"):
            continue
        code = name[:-5]
        rows.append(
            check_catalog(
                code,
                os.path.join(CATALOG_DIR, name),
                source_keys,
                source_set,
                term_re,
            )
        )

    total = len(source_keys)
    print(f"source strings: {total}  catalogs: {len(rows)}")
    print(
        f"{'locale':<12} {'translated':>10} {'same_ok':>8} {'same_gap':>8} "
        f"{'missing':>8} {'cover%':>7}  notes"
    )
    failures = 0
    for row in rows:
        covered = row["translated"] + row["intentional_same"]
        percent = (100.0 * covered / total) if total else 0.0
        notes = []
        if row["error"]:
            notes.append(row["error"])
            failures += 1
        if row["mismatch_count"]:
            failures += 1
            notes.append(f"placeholder/markup mismatch ({row['mismatch_count']})")
        print(
            f"{row['code']:<12} {row['translated']:>10} {row['intentional_same']:>8} "
            f"{row['identical_gap']:>8} {row['missing']:>8} {percent:>6.1f}%  "
            + "; ".join(notes)
        )

    # Full mismatch count: the row only kept samples. Recount failures properly
    # so a catalog with mismatches always fails even when the sample was stored.
    # check_catalog already flags by appending. A catalog with >8 mismatches
    # still has a non-empty list, so failures was incremented. Good.
    # But the printed count says "8+" which is honest. Exit status uses failures.

    print()
    if failures:
        print(f"RESULT fail  {failures} catalog(s) with syntax errors or token mismatches")
        for row in rows:
            if not row["mismatches"]:
                continue
            print(f"  {row['code']}:")
            for sample in row["mismatches"]:
                print(f"    {sample}")
    else:
        print("RESULT ok  no placeholder, markup or syntax errors")

    if args.json:
        payload = {"source_strings": total, "catalogs": rows, "failures": failures}
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, ensure_ascii=False, indent=1)
            handle.write("\n")

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
