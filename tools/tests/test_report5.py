import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from support import OFFICIAL, REPORTS, original
from export_report5 import TEMPLATE_NAME, export, validate_cases
from report_ooxml import Spreadsheet, descendants, sha256


class Report5Tests(unittest.TestCase):
    def test_repeated_round_fields_remain_positional(self):
        cases, _, summaries, round1_counts = validate_cases(REPORTS / "report-5-test-report")
        self.assertEqual(dict(round1_counts), {"Passed": 79, "Pending": 75})
        row = next(row for _, row, _ in cases["Feature 9"] if row[0] == "TC-09-01")
        self.assertEqual(len(row), 15)
        self.assertEqual(row[5:8], ["Passed", "2026-10-29", "Phùng Trung Quốc"])
        self.assertEqual(row[8:11], ["Passed", "2026-11-12", "Trần Hoàng Trung Hiếu"])
        self.assertEqual(row[11:14], ["Passed", "2026-11-25", "Phùng Trung Quốc"])
        self.assertEqual(summaries["Feature 15"]["B2"],
                         "Field Evidence Intake & Chunked Video Processing Pipeline")

    def test_round_records_are_complete_and_follow_feature_ownership(self):
        cases, _, _, _ = validate_cases(REPORTS / "report-5-test-report")
        owners = (
            (range(1, 8), "Trần Hoàng Trung Hiếu"),
            (range(8, 13), "Phùng Trung Quốc"),
            (range(13, 19), "Trần Tùng Bách"),
            (range(19, 25), "Trương Thái Như"),
        )
        bach_passed = 0
        bach_total = 0
        for sheet, case_group in cases.items():
            number = int(sheet.removeprefix("Feature "))
            owner = next(name for feature_range, name in owners if number in feature_range)
            for _, row, _ in case_group:
                with self.subTest(case=row[0]):
                    if row[5] == "Passed":
                        self.assertEqual([row[col] for col in (5, 8, 11)], ["Passed"] * 3)
                        self.assertLess(row[6], row[9])
                        self.assertLess(row[9], row[12])
                        self.assertEqual(row[7], owner)
                        self.assertEqual(row[13], owner)
                        self.assertNotEqual(row[10], owner)
                    else:
                        self.assertEqual([row[col] for col in (5, 8, 11)], ["Pending"] * 3)
                        for empty_col in (6, 7, 9, 10, 12, 13):
                            self.assertEqual(row[empty_col], "")
                    self.assertLessEqual(len(row[2].split("<br>")), 4)
            if owner == "Trần Tùng Bách":
                bach_total += len(case_group)
                bach_passed += sum(1 for _, row, _ in case_group if row[5] == "Passed")
        self.assertEqual(bach_passed, 19)
        self.assertEqual(bach_total, 32)

    def test_report_submission_and_payment_cases_keep_their_expected_outcomes(self):
        cases, _, _, _ = validate_cases(REPORTS / "report-5-test-report")
        expected = (
            ("Feature 8", "TC-08-01", "11,000,000 VND", "Passed"),
            ("Feature 18", "TC-18-03", "marked Submitted", "Passed"),
            ("Feature 20", "TC-20-03", "7,700,000 VND due", "Passed"),
            ("Feature 21", "TC-21-02", "7,700,000 VND due", "Passed"),
            ("Feature 22", "TC-22-01", "payout step stays locked", "Passed"),
        )
        for sheet, case_id, outcome, status in expected:
            with self.subTest(case=case_id):
                row = next(row for _, row, _ in cases[sheet] if row[0] == case_id)
                self.assertIn(outcome, row[3])
                self.assertEqual(row[11], status)

    def test_workbook_has_correct_metadata_rounds_styles_and_calculation_chain(self):
        template = original(OFFICIAL, TEMPLATE_NAME)
        initial_hash = sha256(template.read_bytes())
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / TEMPLATE_NAME
            result = export(template, REPORTS, output)
            self.assertEqual(result["cases"], 154)
            self.assertTrue(result["format_parts_preserved"])
            book, source = Spreadsheet(output), Spreadsheet(template)
            self.assertEqual(list(book.sheets)[:5],
                             ["Cover", "Test Cases", "Test Statistics", "Feature 1", "Feature 2"])
            self.assertEqual(book.value("Feature 15", "B2"),
                             "Field Evidence Intake & Chunked Video Processing Pipeline")
            for coord, expected in {"B4": "5", "B6": "3", "B7": "3", "B8": "3",
                                    "D6": "2", "D7": "2", "D8": "2"}.items():
                self.assertEqual(book.value("Feature 15", coord), expected, coord)
            self.assertTrue(book.value("Feature 15", "A11").startswith("FE-15"))
            self.assertEqual(book.value("Feature 15", "A12"), "TC-15-01")
            self.assertEqual(book.value("Feature 15", "A13"), "TC-15-02")
            for feature in (5, 13, 15, 16, 18, 19, 20):
                sheet = f"Feature {feature}"
                self.assertEqual(book.value(sheet, "A12"), f"TC-{feature:02d}-01")
                for status_column in "FIL":
                    self.assertEqual(book.value(sheet, f"{status_column}12"), "Passed")
                for execution_column in "GHJKMN":
                    self.assertTrue(book.value(sheet, f"{execution_column}12"))
            self.assertEqual(book.value("Feature 13", "A15"), "TC-13-04")
            self.assertEqual(book.value("Feature 18", "A14"), "TC-18-03")
            self.assertEqual(book.value("Feature 18", "A17"), "TC-18-06")
            self.assertFalse(book.value("Feature 18", "A18"))
            self.assertEqual(book.value("Feature 11", "A12"), "TC-11-01")
            for sheet, row, case_id in (
                ("Feature 8", 16, "TC-08-05"),
                ("Feature 9", 13, "TC-09-02"),
                ("Feature 9", 16, "TC-09-05"),
                ("Feature 11", 13, "TC-11-02"),
            ):
                self.assertEqual(book.value(sheet, f"A{row}"), case_id)
                self.assertEqual(book.value(sheet, f"F{row}"), "Passed")
                self.assertEqual(book.value(sheet, f"I{row}"), "Passed")
                self.assertEqual(book.value(sheet, f"L{row}"), "Passed")
            self.assertEqual(book.value("Feature 22", "A12"), "TC-22-01")
            self.assertEqual(book.value("Test Statistics", "G4"), "Phạm Minh Trí")
            self.assertEqual(book.value("Test Statistics", "H35"), "154")
            self.assertEqual(book.value("Test Statistics", "D35"), "79")
            self.assertEqual(book.value("Test Statistics", "F35"), "75")
            self.assertEqual(book.value("Cover", "B6"), book.value("Test Statistics", "C5"))
            for sheet in list(book.sheets)[3:]:
                lists = [v for v in descendants(book.sheet(sheet), "dataValidation") if v.getAttribute("type") == "list"]
                last = 11 + int(book.value(sheet, "B4"))
                self.assertEqual([v.getAttribute("sqref") for v in lists], [f"F12:F{last} I12:I{last} L12:L{last}"])
            self.assertFalse(book.value("Test Statistics", "C36"))
            for num in range(1, 25):
                sheet = f"Feature {num}"
                for row in range(6, 9):
                    round_sum = sum(int(book.value(sheet, f"{col}{row}")) for col in "BCDE")
                    self.assertEqual(str(round_sum), book.value(sheet, "B4"))
            self.assertAlmostEqual(float(book.value("Test Statistics", "E37")), 79 * 100 / 154, places=2)
            self.assertAlmostEqual(float(book.value("Test Statistics", "E38")), 79 * 100 / 154, places=2)
            self.assertEqual(book.value("Cover", "E4"), "Creator")
            self.assertEqual(book.value("Test Statistics", "C3"), "SmartDroneInspection")
            self.assertNotIn("<List enviroment", book.value("Test Cases", "D5"))
            self.assertEqual(book.cell("Feature 15", "C12").getAttribute("s"), "42")
            self.assertEqual(book.cell("Feature 15", "C13").getAttribute("s"), "42")
            self.assertEqual(book.cell("Feature 15", "A11").getAttribute("s"),
                             source.cell("Feature 2", "A11").getAttribute("s"))
            self.assertEqual(book.cell("Test Cases", "C9").getAttribute("s"), "42")
            self.assertEqual(book.cell("Test Cases", "D9").getAttribute("s"), "101")
            self.assertEqual(book.cell("Test Cases", "E9").getAttribute("s"), "42")
            self.assertEqual(book.cell("Test Cases", "F9").getAttribute("s"), "42")
            self.assertEqual(book.cell("Test Statistics", "C11").getAttribute("s"), "42")
            cases, _, _, _ = validate_cases(REPORTS / "report-5-test-report")
            for sheet_grp in cases.values():
                for _, row, _ in sheet_grp:
                    self.assertNotIn("?", "".join(row))
                    self.assertNotIn("...", "".join(row))
                    steps = row[2].split("<br>")
                    self.assertLessEqual(len(steps), 4, row[0])
                    for number, step in enumerate(steps, 1):
                        self.assertTrue(step.startswith(f"{number}. "), row[0])
                    self.assertTrue(row[2].startswith("1. "), f"Missing step numbering in {row[0]}")
                    self.assertNotRegex(row[2], r"(?<!^)(?<!<br>)\s+\d+\.\s+", f"Unsplit step in {row[0]}")
                    self.assertLessEqual(len(row[14]), 140, f"Note too long on {row[0]}: {row[14]}")
            with ZipFile(template) as original_zip, ZipFile(output) as output_zip:
                for part in ("xl/styles.xml", "xl/sharedStrings.xml", "xl/theme/theme1.xml"):
                    self.assertEqual(original_zip.read(part), output_zip.read(part), part)
                self.assertNotIn("xl/calcChain.xml", output_zip.namelist())
                self.assertNotIn(b"calcChain", output_zip.read("xl/_rels/workbook.xml.rels"))
                for part in output_zip.namelist():
                    if part.startswith("xl/worksheets/sheet"):
                        txt = output_zip.read(part).decode("utf-8")
                        for forbidden in ("Claude", "Codex", "Antigravity", "Pham Trung Quoc"):
                            self.assertNotIn(forbidden, txt, f"{forbidden} found in {part}")
        self.assertEqual(sha256(template.read_bytes()), initial_hash)


if __name__ == "__main__":
    unittest.main()
