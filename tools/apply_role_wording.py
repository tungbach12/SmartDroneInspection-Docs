"""Rewrite bare and backticked uppercase role enum tokens in Report 3 prose to readable Title Case.

Under SRS-06 (Option 1), Report 3 defines the canonical uppercase role codes
(`ADMIN`, `MANAGER`, `CUSTOMER`, `INSPECTOR`, `SYSTEM`) only in section 2.1
(Actors) and section 3.1.3 (Screen Authorization). Everywhere else in Report 3
prose, tables, use cases, NFRs, and business rules, roles appear in readable
Title Case (`Admin`, `Manager`, `Customer`, `Inspector`, `System`) so exported
Word documents never read like raw code.

Skipped, deliberately:
  * fenced code blocks             - Mermaid/diagram source
  * section 2.1 Actor table        - defines canonical role code pairs
  * section 3.1.3 Auth matrix      - defines role authorization columns
  * record-of-changes history      - historical change log

Run with --apply after dry-run review, then manually check articles/grammar
(e.g., "a Manager" vs "the system").
"""
from pathlib import Path
import argparse
import re
import sys

REPORTS = Path(__file__).resolve().parent.parent / "reports" / \
    "report-3-software-requirement-specification"

ROLES = [
    ("ADMIN", "Admin"),
    ("MANAGER", "Manager"),
    ("CUSTOMER", "Customer"),
    ("INSPECTOR", "Inspector"),
    ("SYSTEM", "System"),
]


def split_protected(text):
    """Return (segment, is_protected) pairs covering fenced blocks and protected tables."""
    pattern = re.compile(r"```.*?```", re.S)
    out, index = [], 0
    for match in pattern.finditer(text):
        if match.start() > index:
            out.append((text[index:match.start()], False))
        out.append((match.group(0), True))
        index = match.end()
    if index < len(text):
        out.append((text[index:], False))
    return out


def is_protected_line(line: str, in_actor_table: bool, in_auth_table: bool) -> bool:
    return in_actor_table or in_auth_table


def rewrite(text: str, filename: str):
    changed = 0
    out_lines = []
    in_code = False
    in_actor_table = False
    in_auth_table = False
    for line in text.splitlines(keepends=True):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            out_lines.append(line)
            continue
        if in_code:
            out_lines.append(line)
            continue
        if filename.startswith("02-") and stripped.startswith("| # | Actor |"):
            in_actor_table = True
        elif in_actor_table and not stripped.startswith("|"):
            in_actor_table = False
        if filename.startswith("03-") and stripped.startswith("| Screen |"):
            in_auth_table = True
        elif in_auth_table and not stripped.startswith("|"):
            in_auth_table = False

        if is_protected_line(line, in_actor_table, in_auth_table):
            out_lines.append(line)
            continue

        updated = line
        for enum, name in ROLES:
            pattern = re.compile(r"\x60?" + enum + r"\x60?(?![A-Za-z0-9_])")
            updated, hits = pattern.subn(name, updated)
            changed += hits
        out_lines.append(updated)
    return "".join(out_lines), changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true",
                        help="write changes; without it, only report counts")
    parser.add_argument("--include-history", action="store_true",
                        help="also rewrite 00-record-of-changes.md")
    args = parser.parse_args()

    files = sorted(REPORTS.glob("0*.md"))
    if not files:
        sys.exit(f"No Report 3 sources found in {REPORTS}")
    total = 0
    for path in files:
        if path.name.startswith("00-record-of-changes") and not args.include_history:
            print(f"  skip (history): {path.name}")
            continue
        original = path.read_text(encoding="utf-8-sig")
        updated, changed = rewrite(original, path.name)
        if changed:
            total += changed
            print(f"  {path.name}: {changed} replacement(s)")
            if args.apply:
                path.write_text(updated, encoding="utf-8")
        else:
            print(f"  {path.name}: unchanged")
    print(f"Total replacements: {total}")
    if not args.apply:
        print("Dry run. Re-run with --apply to write.")


if __name__ == "__main__":
    main()