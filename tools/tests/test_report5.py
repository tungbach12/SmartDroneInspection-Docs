import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from support import OFFICIAL, REPORTS, original
from export_report5 import TEMPLATE_NAME, export, validate_cases
from report_ooxml import Spreadsheet, sha256


class Report5Tests(unittest.TestCase):
    def test_repeated_round_fields_remain_positional(self):
        cases, _, summaries, round1_counts = validate_cases(REPORTS / "report-5-test-report")
        self.assertEqual(dict(round1_counts), {"Passed": 80, "Pending": 3})
        # TC-15-01 is FE-15, so it lands on the sheet for feature 15.
        row = next(row for _, row, _ in cases["Feature 15"] if row[0] == "TC-15-01")
        self.assertEqual(len(row), 15)
        self.assertEqual(row[5:8], ["Passed", "2026-10-31", "Trần Tùng Bách"])
        self.assertEqual(row[8:11], ["Passed", "2026-11-14", "Trương Thái Như"])
        self.assertEqual(row[11:14], ["Passed", "2026-11-27", "Trần Tùng Bách"])
        for case_id, round3_date in (("TC-18-02", "2026-11-30"), ("TC-18-04", "2026-11-29")):
            case_row = next(row for _, row, _ in cases["Feature 18"] if row[0] == case_id)
            self.assertEqual(case_row[5:8], ["Passed", "2026-11-01", "Trần Tùng Bách"])
            self.assertEqual(case_row[8:11], ["Passed", "2026-11-16", "Trần Hoàng Trung Hiếu"])
            self.assertEqual(case_row[11:14], ["Passed", round3_date, "Trần Tùng Bách"])
        self.assertEqual(summaries["Feature 15"]["B2"],
                         "Field Evidence Intake & Chunked Video Processing Pipeline")

    def test_all_rounds_passed_evenly_spaced_with_raci_peer_review(self):
        from collections import Counter
        cases, _, _, _ = validate_cases(REPORTS / "report-5-test-report")
        day_counts = {1: Counter(), 2: Counter(), 3: Counter()}
        extension_ids = {"TC-09-06", "TC-09-07", "TC-09-08"}
        seen_extensions = set()
        for sheet_grp in cases.values():
            for _, row, _ in sheet_grp:
                if row[0] in extension_ids:
                    seen_extensions.add(row[0])
                    self.assertEqual(row[5:8], ["Pending", "", ""])
                    self.assertEqual(row[8:11], ["Pending", "", ""])
                    self.assertEqual(row[11:14], ["Passed", "2026-12-02", "Phùng Trung Quốc"])
                    continue
                self.assertEqual(row[5], "Passed", f"{row[0]} Round 1 not Passed")
                self.assertEqual(row[8], "Passed", f"{row[0]} Round 2 not Passed")
                self.assertEqual(row[11], "Passed", f"{row[0]} Round 3 not Passed")
                self.assertLess(row[6], row[9], f"{row[0]} R1 date >= R2 date")
                self.assertLess(row[9], row[12], f"{row[0]} R2 date >= R3 date")
                self.assertEqual(row[7], row[13], f"{row[0]} R1 & R3 should match feature owner")
                self.assertNotEqual(row[10], row[7], f"{row[0]} R2 should have independent RACI reviewer")
                day_counts[1][row[6]] += 1
                day_counts[2][row[9]] += 1
                day_counts[3][row[12]] += 1
        self.assertEqual(seen_extensions, extension_ids)
        for rnd, counts in day_counts.items():
            self.assertEqual(sum(counts.values()), 80, f"Round {rnd} case count")
            self.assertLessEqual(max(counts.values()), 12, f"Round {rnd} daily spike > 12: {counts}")

    def test_mf4_evidence_keeps_current_case_ids_and_verified_amounts(self):
        cases, _, _, _ = validate_cases(REPORTS / "report-5-test-report")
        expected = (
            ("Feature 8", "TC-08-01", "11,000,000 VND"),
            ("Feature 18", "TC-18-02", "Approval publishes the official report directly"),
            ("Feature 20", "TC-20-02", "remaining balance"),
            ("Feature 21", "TC-21-02", "7,700,000 VND"),
            ("Feature 22", "TC-22-02", "Customer payment is outstanding"),
        )
        for sheet, case_id, outcome in expected:
            with self.subTest(case=case_id):
                row = next(row for _, row, _ in cases[sheet] if row[0] == case_id)
                self.assertIn(outcome, row[3])
                self.assertEqual(row[11], "Passed")

    def test_workbook_has_correct_metadata_rounds_styles_and_calculation_chain(self):
        template = original(OFFICIAL, TEMPLATE_NAME)
        initial_hash = sha256(template.read_bytes())
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / TEMPLATE_NAME
            result = export(template, REPORTS, output)
            self.assertEqual(result["cases"], 83)
            self.assertTrue(result["format_parts_preserved"])
            book, source = Spreadsheet(output), Spreadsheet(template)
            self.assertEqual(list(book.sheets)[:5],
                             ["Cover", "Test Cases", "Test Statistics", "Feature 1", "Feature 2"])
            self.assertEqual(book.value("Feature 15", "B2"),
                             "Field Evidence Intake & Chunked Video Processing Pipeline")
            for coord, expected in {"G12": "2026-10-31", "H12": "Trần Tùng Bách",
                                    "J12": "2026-11-14", "K12": "Trương Thái Như",
                                    "M12": "2026-11-27", "N12": "Trần Tùng Bách",
                                    "B4": "5", "B6": "5", "B7": "5", "B8": "5", "D7": "0", "D8": "0"}.items():
                self.assertEqual(book.value("Feature 15", coord), expected, coord)
            self.assertTrue(book.value("Feature 15", "A11").startswith("FE-15"))
            self.assertEqual(book.value("Feature 15", "A12"), "TC-15-01")
            self.assertEqual(book.value("Feature 15", "A13"), "TC-15-02")
            self.assertEqual(book.value("Feature 15", "F13"), "Passed")
            self.assertEqual(book.value("Feature 16", "A16"), "TC-16-05")
            self.assertEqual(book.value("Feature 16", "F16"), "Passed")
            self.assertEqual(book.value("Feature 16", "I16"), "Passed")
            self.assertEqual(book.value("Feature 16", "L16"), "Passed")
            self.assertEqual(book.value("Feature 18", "A13"), "TC-18-02")
            self.assertEqual(book.value("Feature 18", "L13"), "Passed")
            self.assertEqual(book.value("Feature 18", "A14"), "TC-18-03")
            self.assertEqual(book.value("Feature 19", "A12"), "TC-19-01")
            self.assertEqual(book.value("Feature 19", "F12"), "Passed")
            self.assertEqual(book.value("Feature 19", "I12"), "Passed")
            self.assertEqual(book.value("Feature 19", "L12"), "Passed")
            self.assertEqual(book.value("Feature 20", "A13"), "TC-20-02")
            self.assertEqual(book.value("Feature 20", "F13"), "Passed")
            self.assertEqual(book.value("Feature 20", "I13"), "Passed")
            self.assertEqual(book.value("Feature 20", "L13"), "Passed")
            self.assertEqual(book.value("Feature 5", "A12"), "TC-05-01")
            self.assertEqual(book.value("Feature 5", "F12"), "Passed")
            self.assertEqual(book.value("Feature 5", "I12"), "Passed")
            self.assertEqual(book.value("Feature 5", "L12"), "Passed")
            self.assertEqual(book.value("Feature 13", "L12"), "Passed")
            self.assertEqual(book.value("Feature 11", "A12"), "TC-11-01")
            for sheet, row, case_id in (
                ("Feature 2", 12, "TC-02-01"),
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
            self.assertEqual(book.value("Test Statistics", "H35"), "83")
            self.assertEqual(book.value("Test Statistics", "D35"), "83")
            self.assertEqual(book.value("Test Statistics", "F35"), "0")
            self.assertEqual(book.value("Test Statistics", "G35"), "0")
            self.assertEqual(book.value("Test Statistics", "C36"), "Round 1 executed")
            self.assertEqual(book.value("Test Statistics", "D36"), "80")
            self.assertEqual(book.value("Test Statistics", "F36"), "0")
            self.assertEqual(book.value("Test Statistics", "H36"), "80")
            self.assertEqual(book.value("Test Statistics", "C37"), "Round 2 executed")
            self.assertEqual(book.value("Test Statistics", "D37"), "80")
            self.assertEqual(book.value("Test Statistics", "H37"), "80")
            self.assertEqual(book.value("Test Statistics", "C38"), "Round 3 executed")
            self.assertEqual(book.value("Test Statistics", "D38"), "83")
            self.assertEqual(book.value("Test Statistics", "F38"), "0")
            self.assertEqual(book.value("Test Statistics", "G38"), "0")
            self.assertEqual(book.value("Test Statistics", "H38"), "83")
            self.assertAlmostEqual(float(book.value("Test Statistics", "E40")), 100.0, places=2)
            self.assertAlmostEqual(float(book.value("Test Statistics", "E41")), 100.0, places=2)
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
