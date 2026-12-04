#!/usr/bin/env python3
"""Read-only fleet inventory checker for the Starlink bootloop bundle.

Validates a CSV against house thresholds: no contact, untested backup links,
unknown firmware, missing identifiers. Makes no network calls and changes
nothing.

Usage:
    python3 check_fleet.py inventory.csv [--today YYYY-MM-DD] [--strict]

Exit status: 0 = no findings, 1 = findings, 2 = bad input.
"""
import argparse
import csv
import datetime as dt
import sys

REQUIRED = ("serial", "site", "owner", "role")
CONTACT_DAYS = 30            # any role
BACKUP_CONTACT_DAYS = 14     # backup and spare roles
TEST_DAYS = 90               # backup links must carry test traffic
BOOTLOOP_BUILD = "2026.01.02.cr71031"


def parse_date(value):
    value = (value or "").strip()
    if not value:
        return None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%Y/%m/%d"):
        try:
            return dt.datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    return None


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            raise ValueError("empty CSV")
        rows = [dict(r) for r in reader]
        return reader.fieldnames, rows


def check(rows, today, strict=False):
    findings = []
    counts = {"rows": len(rows), "bootloop_build": 0, "unknown_fw": 0,
              "stale": 0, "untested": 0}

    for i, row in enumerate(rows, start=2):   # line 1 is the header
        serial = (row.get("serial") or "").strip() or f"line-{i}"
        role = (row.get("role") or "").strip().lower()
        firmware = (row.get("firmware") or "").strip()

        for field in REQUIRED:
            if not (row.get(field) or "").strip():
                findings.append((serial, f"missing required field '{field}'"))

        last_contact = parse_date(row.get("last_contact"))
        tested = parse_date(row.get("tested"))

        if last_contact is None:
            findings.append((serial, "last_contact missing or unparseable"))
        else:
            age = (today - last_contact).days
            limit = BACKUP_CONTACT_DAYS if role in ("backup", "spare") else CONTACT_DAYS
            if age > limit:
                counts["stale"] += 1
                findings.append(
                    (serial, f"no contact for {age} days (limit {limit}, role {role or '?'})"))

        if role in ("backup", "spare"):
            if tested is None:
                findings.append((serial, "backup/spare has no test date"))
            elif (today - tested).days > TEST_DAYS:
                counts["untested"] += 1
                findings.append(
                    (serial, f"not tested for {(today - tested).days} days (limit {TEST_DAYS})"))

        if not firmware or firmware.lower() in ("unknown", "n/a", "none"):
            counts["unknown_fw"] += 1
            findings.append((serial, "firmware version unverified"))
        else:
            seen = parse_date(row.get("firmware_seen"))
            if seen is None:
                findings.append((serial, "firmware_seen missing: version has no date"))
            if firmware == BOOTLOOP_BUILD:
                counts["bootloop_build"] += 1
                findings.append(
                    (serial, f"runs {BOOTLOOP_BUILD}: do not force a re-update; monitor"))

        if strict and (row.get("traffic") or "").strip().lower() not in ("yes", "no"):
            findings.append((serial, "traffic field should be yes/no"))

    return findings, counts


def main(argv=None):
    ap = argparse.ArgumentParser(description="Read-only Starlink fleet inventory checker")
    ap.add_argument("csv_path")
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD) for testing")
    ap.add_argument("--strict", action="store_true", help="also flag malformed free-text fields")
    args = ap.parse_args(argv)

    today = parse_date(args.today) if args.today else dt.date.today()
    if today is None:
        print("bad --today value", file=sys.stderr)
        return 2

    try:
        fields, rows = load(args.csv_path)
    except (OSError, ValueError) as exc:
        print(f"cannot read {args.csv_path}: {exc}", file=sys.stderr)
        return 2

    for field in REQUIRED:
        if field not in fields:
            print(f"missing column '{field}' in {args.csv_path}", file=sys.stderr)
            return 2

    findings, counts = check(rows, today, args.strict)

    print(f"rows={counts['rows']} on bootloop build={counts['bootloop_build']} "
          f"unverified firmware={counts['unknown_fw']} stale={counts['stale']} "
          f"untested backup/spare={counts['untested']}")
    if not findings:
        print("clean: no findings")
        return 0

    print(f"findings={len(findings)}")
    for serial, message in findings:
        print(f"  {serial}: {message}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
