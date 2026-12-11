import base64
import html
import json
import re
import unittest
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path
from tempfile import TemporaryDirectory

from support import OFFICIAL, REPORTS
import export_report1
import export_report3
import export_report4
from export_common import original
from report_ooxml import Package, descendants


GROUP_A_REPORTS = (
    "report-1-project-introduction",
    "report-2-project-management-plan",
    "report-3-software-requirement-specification",
    "report-5-test-documentation",
    "report-6-software-user-guides",
)

GROUP_A_SKIP_FILES = {"README.md", "_index.md", "00-record-of-changes.md"}
ALLOWED_PROSE_SLASHES = re.compile(r"^(?:\d+/\d+|N/A|I/O|UI/UX|CI/CD|Wi-Fi)$")
INLINE_LINK_RE = re.compile(r"\[[^\]]*\]\([^)]+\)")
URL_RE = re.compile(r"https?://\S+")
INLINE_CODE_RE = re.compile(r"`[^`]+`")
PROSE_SLASH_RE = re.compile(r"(?<![:/\w])[A-Za-z0-9-]+/[A-Za-z0-9-]+(?!/|\w)")
SNAKE_ENUM_RE = re.compile(r"\b[A-Z]{2,}_[A-Z0-9_]+\b")


def parse_roc_rows(path: Path) -> tuple[int, int]:
    """Return (content_rows, blank_rows) from the first markdown table in a Record of Changes file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    table_lines: list[str] = []
    in_table = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            in_table = True
            table_lines.append(stripped)
        elif in_table:
            break
    if len(table_lines) < 3:
        raise AssertionError(f"Expected markdown table in {path}")
    content_rows = 0
    blank_rows = 0
    for row in table_lines[2:]:
        cells = [cell.strip() for cell in row.strip("|").split("|")]
        if any(cells):
            content_rows += 1
        else:
            blank_rows += 1
    return content_rows, blank_rows


def iter_group_a_prose_lines(report_dir: Path):
    """Yield (path, line_number, raw_line, cleaned_line) outside code blocks and inline code."""
    for md_path in sorted(report_dir.rglob("*.md")):
        if md_path.name in GROUP_A_SKIP_FILES:
            continue
        in_code = False
        for line_no, raw in enumerate(md_path.read_text(encoding="utf-8").splitlines(), 1):
            if raw.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            cleaned = INLINE_LINK_RE.sub("", raw)
            cleaned = URL_RE.sub("", cleaned)
            cleaned = INLINE_CODE_RE.sub("", cleaned)
            yield md_path, line_no, raw, cleaned


class StandardsComplianceTests(unittest.TestCase):
    def test_std07_record_of_changes_row_limits(self):
        reports_1_to_5 = [
            REPORTS / "report-1-project-introduction" / "report1-project-introduction.md",
            REPORTS / "report-2-project-management-plan" / "report2-project-management-plan.md",
            REPORTS / "report-3-software-requirement-specification" / "00-record-of-changes.md",
            REPORTS / "report-4-software-design-document" / "00-record-of-changes.md",
            REPORTS / "report-5-test-documentation" / "00-record-of-changes.md",
            REPORTS / "report-5-test-report" / "00-cover" / "record-of-changes.md",
        ]
        for roc_path in reports_1_to_5:
            content_rows, blank_rows = parse_roc_rows(roc_path)
            self.assertGreaterEqual(content_rows, 1, f"{roc_path} must retain at least 1 RoC row")
            self.assertLessEqual(content_rows, 3, f"{roc_path} exceeds 3 consolidated RoC rows ({content_rows})")
            self.assertGreaterEqual(blank_rows, 3, f"{roc_path} must retain blank RoC template rows")

        report6_roc = REPORTS / "report-6-software-user-guides" / "00-record-of-changes.md"
        content_rows, blank_rows = parse_roc_rows(report6_roc)
        self.assertIn(content_rows, (0, 1), f"{report6_roc} must have 0 or 1 RoC content row ({content_rows})")
        self.assertGreaterEqual(blank_rows, 3, f"{report6_roc} must retain blank RoC template rows")

        report7_roc = REPORTS / "report-7-final-project-report" / "00-record-of-changes.md"
        content_rows, blank_rows = parse_roc_rows(report7_roc)
        self.assertEqual(content_rows, 1, f"{report7_roc} must have exactly 1 RoC content row ({content_rows})")
        self.assertGreaterEqual(blank_rows, 3, f"{report7_roc} must retain blank RoC template rows")

    def test_std08_submission_index_version_and_word_toc_flags(self):
        readme_text = (REPORTS / "report-5-test-report" / "README.md").read_text(encoding="utf-8")
        version_match = re.search(r"Version[:\s]+`?v?([0-9]+\.[0-9]+)`?", readme_text)
        self.assertIsNotNone(version_match, "Expected Version entry in report-5-test-report/README.md")
        expected_version = f"v{version_match.group(1)}"

        index_text = (REPORTS / "report-7-final-project-report" / "07-submission-index.md").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            expected_version,
            index_text,
            f"Report 7 submission index must match Report 5 workbook version ({expected_version})",
        )

        with TemporaryDirectory() as temp:
            for exporter in (export_report1, export_report3, export_report4):
                template = original(OFFICIAL, exporter.TEMPLATE_NAME)
                output = Path(temp) / exporter.TEMPLATE_NAME
                exporter.export(template, REPORTS, output)
                settings = Package(output).xml("word/settings.xml")
                update_vals = [n.getAttribute("w:val") for n in descendants(settings, "updateFields")]
                self.assertIn("true", update_vals, f"{exporter.TEMPLATE_NAME} missing w:updateFields=true")

    def test_std04_group_a_business_prose_clarity(self):
        violations: list[str] = []
        for report_name in GROUP_A_REPORTS:
            report_dir = REPORTS / report_name
            for md_path, line_no, raw, cleaned in iter_group_a_prose_lines(report_dir):
                rel = md_path.relative_to(REPORTS)
                if "->" in cleaned:
                    violations.append(f"ASCII arrow in {rel}:{line_no}: {raw.strip()}")
                snakes = SNAKE_ENUM_RE.findall(cleaned)
                if snakes:
                    violations.append(f"Internal enum {snakes} in {rel}:{line_no}: {raw.strip()}")
                slashes = [s for s in PROSE_SLASH_RE.findall(cleaned) if not ALLOWED_PROSE_SLASHES.match(s)]
                if slashes:
                    violations.append(f"Slash chaining {slashes} in {rel}:{line_no}: {raw.strip()}")

        r3_fe = (REPORTS / "report-3-software-requirement-specification" / "03-functional-requirements.md").read_text(
            encoding="utf-8"
        )
        for line_no, line in enumerate(r3_fe.splitlines(), 1):
            if re.match(r"^###\s+3\.\d+.*MF[1-4]", line):
                violations.append(f"Repeated MF tag in Report 3 §3 heading line {line_no}: {line}")

        r1_text = (REPORTS / "report-1-project-introduction" / "report1-project-introduction.md").read_text(
            encoding="utf-8"
        )
        for line_no, line in enumerate(r1_text.splitlines(), 1):
            if re.match(r"^- \*\*MF[1-4]\b", line):
                violations.append(f"Repeated MF prefix in Report 1 §6.1 bullet line {line_no}: {line}")

        r4_dir = REPORTS / "report-4-software-design-document"
        for md_path, line_no, raw, cleaned in iter_group_a_prose_lines(r4_dir):
            if cleaned.strip().startswith("|") or md_path.name == "00-record-of-changes.md":
                continue
            slashes = [
                s
                for s in PROSE_SLASH_RE.findall(cleaned)
                if not re.match(r"^(?:\d+/\d+|N/A|I/O|UI/UX|pass/fail|read-only|CI/CD|Wi-Fi|HTTP/HTTPS|TLS/HTTPS|GET/POST|PK/FK|v1)$", s)
            ]
            if slashes:
                violations.append(f"Report 4 prose slash {slashes} in {md_path.name}:{line_no}: {raw.strip()}")

        r5_features = REPORTS / "report-5-test-report" / "03-features"
        for fe_path in sorted(r5_features.glob("fe-*.md")):
            for line_no, raw in enumerate(fe_path.read_text(encoding="utf-8").splitlines(), 1):
                if raw.startswith("| TC-"):
                    cells = [c.strip() for c in raw.strip("|").split("|")]
                    for col_name, cell_val in zip(("Desc", "Pre", "Proc", "Expected"), cells[1:5]):
                        cleaned = INLINE_CODE_RE.sub("", cell_val)
                        slashes = [
                            s
                            for s in PROSE_SLASH_RE.findall(cleaned)
                            if not ALLOWED_PROSE_SLASHES.match(s) and s not in {"pass/fail", "read-only"}
                        ]
                        if slashes:
                            violations.append(
                                f"Report 5 {fe_path.name}:{line_no} {cells[0]}[{col_name}] slash chaining {slashes}"
                            )

        self.assertEqual(violations, [], "\n".join(violations))

    def test_tst07_greenfield_blackbox_test_cases(self):
        """Forbid PR-diff / retired-feature phrasing and >4-step patchwork procedures in Report 5."""
        diff_phrasing_re = re.compile(
            r"(?:retired\s+(?:approval|review)\s+action"
            r"|without\s+hardcoded"
            r"|without\s+fixed\s+percentage"
            r"|without\s+quoting\s+a\s+fixed\s+percentage"
            r"|omit\s+VAT\s+row"
            r"|no\s+VAT\s+row"
            r"|zero\s+maintenance\s+work-?order)",
            re.I,
        )
        violations: list[str] = []
        r5_features = REPORTS / "report-5-test-report" / "03-features"
        for fe_path in sorted(r5_features.glob("fe-*.md")):
            for line_no, raw in enumerate(fe_path.read_text(encoding="utf-8").splitlines(), 1):
                if not raw.startswith("| TC-"):
                    continue
                cells = [c.strip() for c in raw.strip("|").split("|")]
                tc_id = cells[0]
                for col_name, cell_val in zip(("Desc", "Proc", "Expected", "Pre", "Note"), (cells[1], cells[2], cells[3], cells[4], cells[-1])):
                    match = diff_phrasing_re.search(cell_val)
                    if match:
                        violations.append(
                            f"TST-07 diff phrasing '{match.group(0)}' in {fe_path.name}:{line_no} {tc_id}[{col_name}]"
                        )
                steps = re.findall(r"(?:^|<br>)\s*(\d+)\.\s", cells[2])
                if len(steps) > 4:
                    violations.append(
                        f"TST-07 patchwork >4 steps ({len(steps)}) in {fe_path.name}:{line_no} {tc_id}"
                    )

        case_list = (REPORTS / "report-5-test-report" / "01-test-cases" / "test-case-list.md").read_text(encoding="utf-8")
        for line_no, raw in enumerate(case_list.splitlines(), 1):
            if raw.startswith("|") and "[TC-" in raw:
                match = diff_phrasing_re.search(raw)
                if match:
                    violations.append(f"TST-07 diff phrasing '{match.group(0)}' in test-case-list.md:{line_no}")

        self.assertEqual(violations, [], "\n".join(violations))

    def test_std10_present_state_prose_and_diagrams(self):
        """Enforce STD-10 present-state canon across Reports 1-7, DBML, diagrams, and JUnit tracing."""
        retired_re = re.compile(
            r"(?:\bPayOS\b|\bMAINTENANCE_ENGINEER\b|\bVAT_RATE\b|\bTNCN\b|Pre-VAT|five-part|five-way|"
            r"historical_note|requiresPayoutBeforePublish|\bno longer\b|\bused to be\b|instead of VAT|"
            r"without waiting for Inspector payout|\bdropped from\b|\bremoved legacy\b|"
            r"\bchanged from\b|\bmoved from\b|\bsplit (?:out )?from\b|\breplaced the former\b|\bswitched to\b|"
            r"đã thay đổi theo hướng|không còn .* nữa mà đổi thành|trước đây .* nay chuyển sang)",
            re.IGNORECASE,
        )
        violations: list[str] = []

        # 1. Reports 1-7 active prose (excluding RoC and README metadata)
        for md_path in sorted(REPORTS.rglob("*.md")):
            rel = md_path.relative_to(REPORTS)
            if not rel.parts[0].startswith("report-"):
                continue
            if md_path.name in {"00-record-of-changes.md", "record-of-changes.md", "README.md"} or "generated" in rel.parts:
                continue
            in_code = False
            for line_no, raw in enumerate(md_path.read_text(encoding="utf-8").splitlines(), 1):
                if raw.strip().startswith("```"):
                    in_code = not in_code
                    continue
                if in_code:
                    continue
                cleaned = INLINE_CODE_RE.sub("", raw)
                match = retired_re.search(cleaned)
                if match:
                    violations.append(f"STD-10 retired/contrastive term '{match.group(0)}' in {rel}:{line_no}")

        # 2. Physical DBML schema parity (V90 commission-only & 3-bucket refunds)
        diagrams_dir = REPORTS.parent / "diagrams"
        dbml_text = (diagrams_dir / "smartdrone-physical-erd.dbml").read_text(encoding="utf-8").lower()
        for required_token in ("service_payments", "service_refunds", "inspector_receivables", "commission_rate"):
            if required_token not in dbml_text:
                violations.append(f"DBML missing required V90 token: {required_token}")
        for retired_token in ("vat_rate", "tncn", "withholding", "maintenance_work_orders"):
            if retired_token in dbml_text:
                violations.append(f"DBML retains retired token: {retired_token}")

        # 3. Draw.io diagrams present-state parity
        drawio_retired_re = re.compile(
            r"(?:\bPayOS\b|\bMAINTENANCE_ENGINEER\b|\bVAT_RATE\b|\bTNCN\b|Pre-VAT|"
            r"requiresPayoutBeforePublish|historical_note)",
            re.IGNORECASE,
        )
        for drawio_path in sorted(diagrams_dir.glob("*.drawio")):
            root = ET.parse(drawio_path).getroot()
            for diagram in root.findall(".//diagram"):
                tab_name = diagram.attrib.get("name", "?")
                raw_text = html.unescape(re.sub(r"<[^>]+>", " ", ET.tostring(diagram, encoding="unicode")))
                if diagram.text and diagram.text.strip():
                    try:
                        raw_xml = zlib.decompress(base64.b64decode(diagram.text.strip()), -zlib.MAX_WBITS).decode("utf-8")
                        raw_text += " " + html.unescape(re.sub(r"<[^>]+>", " ", raw_xml))
                    except Exception:
                        pass
                match = drawio_retired_re.search(raw_text)
                if match:
                    violations.append(f"Diagram {drawio_path.name} [{tab_name}] retains retired term '{match.group(0)}'")

        # 4. Unit test JSON JUnit method parity against live backend test suite
        backend_tests_dir = REPORTS.parents[1] / "SmartDroneInspection-backend" / "src" / "test" / "java"
        if backend_tests_dir.is_dir():
            test_sources = "\n".join(
                p.read_text(encoding="utf-8", errors="ignore")
                for p in backend_tests_dir.rglob("*Test.java")
            )
            unit_data = json.loads((REPORTS / "report-5-unit-test" / "unit-test-data.json").read_text(encoding="utf-8"))
            for fn in unit_data["functions"]:
                for case in fn["cases"]:
                    method = case["method"]
                    if f"{method}(" not in test_sources:
                        violations.append(f"Unit test method missing in backend suite: {fn['code']}::{method}")

        self.assertEqual(violations, [], "\n".join(violations))

    def test_srs06_report3_plain_role_and_enum_hygiene(self):
        """Enforce SRS-01/SRS-04/SRS-06: no ALL-CAPS role/status enums or code leaks in Report 3 prose & diagrams."""
        r3_dir = REPORTS / "report-3-software-requirement-specification"
        role_re = re.compile(r"\x60?\b(?:ADMIN|MANAGER|CUSTOMER|INSPECTOR|SYSTEM)\b\x60?")
        leaked_re = re.compile(
            r"(?:\x60?\b(?:OPEN|APPROVED|PAID)\b\x60?"
            r"|\b(?:commissionRate|maxLength|suggestedName|backend|endpoint|FYI|Flutter|OpenAI)\b)"
        )
        violations: list[str] = []

        for md_path in sorted(r3_dir.glob("0*.md")):
            if md_path.name == "00-record-of-changes.md":
                continue
            lines = md_path.read_text(encoding="utf-8").splitlines()
            in_fm = False
            in_code = False
            in_actor_table = False
            in_auth_table = False
            for line_no, raw in enumerate(lines, 1):
                stripped = raw.strip()
                if line_no == 1 and stripped == "---":
                    in_fm = True
                    continue
                if in_fm:
                    if stripped == "---":
                        in_fm = False
                    continue
                if stripped.startswith("```"):
                    in_code = not in_code
                    continue
                if in_code:
                    continue
                if md_path.name == "02-user-requirements.md" and stripped.startswith("| # | Actor |"):
                    in_actor_table = True
                elif in_actor_table and not stripped.startswith("|"):
                    in_actor_table = False
                if md_path.name == "03-functional-requirements.md" and stripped.startswith("| Screen |"):
                    in_auth_table = True
                elif in_auth_table and not stripped.startswith("|"):
                    in_auth_table = False

                cleaned = INLINE_LINK_RE.sub("", URL_RE.sub("", raw))
                if not (in_actor_table or in_auth_table):
                    for m in role_re.finditer(cleaned):
                        violations.append(
                            f"SRS-06 uppercase role '{m.group(0)}' in {md_path.name}:{line_no}: {stripped[:100]}"
                        )
                for m in SNAKE_ENUM_RE.finditer(cleaned):
                    violations.append(
                        f"SRS-04 snake-case enum '{m.group(0)}' in {md_path.name}:{line_no}: {stripped[:100]}"
                    )
                for m in leaked_re.finditer(cleaned):
                    violations.append(
                        f"SRS-01/SRS-04 leaked token '{m.group(0)}' in {md_path.name}:{line_no}: {stripped[:100]}"
                    )

        diagrams_dir = REPORTS.parent / "diagrams"
        r3_diagrams = (
            "smartdrone-context-diagram.drawio",
            "smartdrone-use-case-diagrams.drawio",
            "smartdrone-activity-diagrams.drawio",
            "smartdrone-screen-flow-diagrams.drawio",
            "smartdrone-erd-diagrams.drawio",
        )
        diag_leak_re = re.compile(r"\b(?:PAYMENT_DUE|APPROVED|PAID|OPEN|IPN|RAG|LLM)\b")
        for diag_name in r3_diagrams:
            root = ET.parse(diagrams_dir / diag_name).getroot()
            for diagram in root.findall(".//diagram"):
                tab_name = diagram.attrib.get("name", "?")
                raw_text = html.unescape(re.sub(r"<[^>]+>", " ", ET.tostring(diagram, encoding="unicode")))
                for m in diag_leak_re.finditer(raw_text):
                    violations.append(f"Diagram {diag_name} [{tab_name}] retains code term '{m.group(0)}'")
                for m in SNAKE_ENUM_RE.finditer(raw_text):
                    violations.append(f"Diagram {diag_name} [{tab_name}] retains snake enum '{m.group(0)}'")

        self.assertEqual(violations, [], "\n".join(violations))


if __name__ == "__main__":
    unittest.main()
