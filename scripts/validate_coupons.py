#!/usr/bin/env python3
"""Validate data/coupons.json.

Uses only the Python standard library so it runs anywhere without installing
dependencies. It enforces the structure described in data/coupons.schema.json
plus cross-field rules that keep the directory trustworthy:

* verified-active coupons must come from an official source, have a
  last_verified date, and must not be past their expiry date;
* expired coupons must not carry a future expiry date;
* ids are unique, and a code appears at most once per promotion;
* every verified-active code is listed in README.md.

Usage:
    python3 scripts/validate_coupons.py [--today YYYY-MM-DD]

Exit code 0 means valid; 1 means at least one error was found.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "coupons.json"
README = ROOT / "README.md"

REQUIRED = {
    "id": str, "code": str, "promotion": str, "applies_to": str,
    "certifications": list, "discount": str, "starts": (str, type(None)),
    "expires": (str, type(None)), "period": (str, type(None)),
    "date_confidence": str, "status": str, "source_type": str,
    "source_url": (str, type(None)), "last_verified": (str, type(None)),
    "notes": str,
}
ENUMS = {
    "status": {"verified-active", "unverified", "expired"},
    "source_type": {"official", "third-party", "community"},
    "date_confidence": {"exact", "approximate", "unknown"},
}
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
CODE_RE = re.compile(r"^[A-Za-z0-9_-]{3,40}$")
PERIOD_RE = re.compile(r"^\d{4}(-\d{2})?$")


def parse_date(value: str | None, field: str, where: str, errors: list[str]) -> dt.date | None:
    if value is None:
        return None
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        errors.append(f"{where}: '{field}' must be YYYY-MM-DD, got {value!r}")
        return None


def validate(doc: dict, today: dt.date, readme_text: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    allowed_top = {"$schema", "last_updated", "coupons"}
    for key in doc:
        if key not in allowed_top:
            errors.append(f"top level: unexpected key '{key}'")
    parse_date(doc.get("last_updated"), "last_updated", "top level", errors)
    coupons = doc.get("coupons")
    if not isinstance(coupons, list):
        return errors + ["top level: 'coupons' must be an array"], warnings

    seen_ids: set[str] = set()
    seen_code_promo: set[tuple[str, str]] = set()

    for i, c in enumerate(coupons):
        where = f"coupons[{i}] ({c.get('code', '?') if isinstance(c, dict) else '?'})"
        if not isinstance(c, dict):
            errors.append(f"{where}: entry must be an object")
            continue

        for key, typ in REQUIRED.items():
            if key not in c:
                errors.append(f"{where}: missing required field '{key}'")
            elif not isinstance(c[key], typ):
                errors.append(f"{where}: field '{key}' has wrong type")
        for key in c:
            if key not in REQUIRED:
                errors.append(f"{where}: unexpected field '{key}'")
        if any(e.startswith(where) for e in errors):
            continue

        for key, allowed in ENUMS.items():
            if c[key] not in allowed:
                errors.append(f"{where}: '{key}' must be one of {sorted(allowed)}")

        if not ID_RE.match(c["id"]):
            errors.append(f"{where}: id must be lowercase and hyphenated")
        if c["id"] in seen_ids:
            errors.append(f"{where}: duplicate id '{c['id']}'")
        seen_ids.add(c["id"])

        if not CODE_RE.match(c["code"]):
            errors.append(f"{where}: code contains invalid characters")
        key = (c["code"].upper(), c["promotion"])
        if key in seen_code_promo:
            errors.append(f"{where}: code listed twice for the same promotion")
        seen_code_promo.add(key)

        if c["period"] is not None and not PERIOD_RE.match(c["period"]):
            errors.append(f"{where}: period must be YYYY or YYYY-MM")
        if c["source_url"] is not None and not c["source_url"].startswith("https://"):
            errors.append(f"{where}: source_url must use https://")
        if len(set(c["certifications"])) != len(c["certifications"]):
            errors.append(f"{where}: certifications contains duplicates")

        starts = parse_date(c["starts"], "starts", where, errors)
        expires = parse_date(c["expires"], "expires", where, errors)
        verified = parse_date(c["last_verified"], "last_verified", where, errors)
        if starts and expires and starts > expires:
            errors.append(f"{where}: starts is after expires")
        if verified and verified > today:
            errors.append(f"{where}: last_verified is in the future")

        status = c["status"]
        if status == "verified-active":
            if c["source_type"] != "official":
                errors.append(f"{where}: verified-active coupons require source_type 'official'")
            if not c["source_url"]:
                errors.append(f"{where}: verified-active coupons require a source_url")
            if not verified:
                errors.append(f"{where}: verified-active coupons require last_verified")
            if expires and expires < today:
                errors.append(f"{where}: expired on {expires} but status is verified-active; move it to 'expired'")
            if verified and (today - verified).days > 30:
                warnings.append(f"{where}: last verified more than 30 days ago; please re-check")
            if not re.search(rf"(?<![A-Za-z0-9_]){re.escape(c['code'])}(?![A-Za-z0-9_])", readme_text):
                errors.append(f"{where}: verified-active code is not listed in README.md")
        elif status == "unverified":
            if expires and expires < today:
                errors.append(f"{where}: past its reported expiry on {expires}; move it to 'expired'")
        elif status == "expired":
            if expires and expires > today:
                warnings.append(f"{where}: marked expired but expires date {expires} is in the future")

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--today", help="override today's date (YYYY-MM-DD), for testing")
    args = parser.parse_args()
    today = dt.date.fromisoformat(args.today) if args.today else dt.datetime.now(dt.timezone.utc).date()

    try:
        doc = json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read {DATA.relative_to(ROOT)}: {exc}")
        return 1
    readme_text = README.read_text(encoding="utf-8") if README.exists() else ""

    errors, warnings = validate(doc, today, readme_text)
    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    counts: dict[str, int] = {}
    for c in doc.get("coupons", []):
        if isinstance(c, dict):
            counts[c.get("status", "?")] = counts.get(c.get("status", "?"), 0) + 1
    summary = ", ".join(f"{v} {k}" for k, v in sorted(counts.items()))
    print(f"Checked {sum(counts.values())} entries ({summary}) against {today}.")
    if errors:
        print(f"FAILED with {len(errors)} error(s).")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
