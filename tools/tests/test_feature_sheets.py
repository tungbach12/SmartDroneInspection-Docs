"""Report 5 must expose one workbook sheet per Report 3 feature (FE-01..FE-24)."""
import re
import tempfile
import unittest
from pathlib import Path

from support import OFFICIAL, REPORTS, original
from export_report5 import FEATURE_SHEETS, TEMPLATE_NAME, export
from report_ooxml import Spreadsheet, descendants, find_table, plain

SHEET_COUNT = 24
EXPECTED_CASE_COUNTS = {
    f"Feature {number}": count
    for number, count in enumerate(
        (3, 3, 3, 3, 3, 3, 3, 6, 8, 3, 2, 3, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3), 1
    )
}


def generated_workbook():
    template = original(OFFICIAL, TEMPLATE_NAME)
    temp = tempfile.TemporaryDirectory()
    output = Path(temp.name) / TEMPLATE_NAME
    export(template, REPORTS, output)
    return Spreadsheet(output), temp


class FeatureSheetTests(unittest.TestCase):
    def test_workbook_has_one_sheet_per_report3_feature(self):
        book, temp = generated_workbook()
        with temp:
            names = list(book.sheets)
            self.assertEqual(names[:3], ["Cover", "Test Cases", "Test Statistics"])
            self.assertEqual(names[3:], [f"Feature {n}" for n in range(1, SHEET_COUNT + 1)])
            self.assertEqual(len(names[3:]), SHEET_COUNT)

    def test_each_sheet_names_its_own_report3_feature(self):
        book, temp = generated_workbook()
        with temp:
            for number, sheet in enumerate(FEATURE_SHEETS, 1):
                label = book.value(sheet, "B2")
                self.assertTrue(label, f"{sheet} has no Feature name in B2")
                self.assertNotIn("<", label, f"{sheet} still shows the template placeholder")

    def test_every_fe_source_has_its_own_matching_summary_block(self):
        feature_dir = REPORTS / "report-5-test-report/03-features"
        sources = sorted(feature_dir.glob("fe-*.md"))
        self.assertEqual(len(sources), SHEET_COUNT)
        for number, source in enumerate(sources, 1):
            summary = find_table(source, "Cell")
            self.assertEqual(summary[0], ["Cell", "Label", "Value"], source.name)
            values = {plain(row[0]): plain(row[2]) for row in summary[1:]}
            self.assertIn("B2", values, f"{source.name} has no Feature summary")
            self.assertIn("B3", values, f"{source.name} has no Test requirement")
            self.assertNotIn("<", values["B2"], source.name)
            self.assertNotIn("<", values["B3"], source.name)

    def test_all_twenty_four_sheets_are_populated(self):
        book, temp = generated_workbook()
        with temp:
            for sheet in FEATURE_SHEETS:
                self.assertEqual(book.value(sheet, "B4"), str(EXPECTED_CASE_COUNTS[sheet]), sheet)
                self.assertGreaterEqual(int(book.value(sheet, "B4")), 1, sheet)

    def test_case_ids_land_on_the_sheet_matching_their_feature(self):
        book, temp = generated_workbook()
        with temp:
            counts = {}
            for sheet in FEATURE_SHEETS:
                data = descendants(book.sheet(sheet), "sheetData")[0]
                ids = []
                for row in data.getElementsByTagName("row"):
                    if int(row.getAttribute("r")) < 12:
                        continue
                    for cell in row.getElementsByTagName("c"):
                        ref = cell.getAttribute("r")
                        if re.fullmatch(r"A\d+", ref):
                            value = book.value(sheet, ref)
                            if re.fullmatch(r"TC-\d{2}-\d{2}", value or ""):
                                ids.append(value)
                counts[sheet] = ids
                feature_number = int(sheet.removeprefix("Feature "))
                self.assertEqual(ids, [
                    f"TC-{feature_number:02d}-{case_number:02d}"
                    for case_number in range(1, EXPECTED_CASE_COUNTS[sheet] + 1)
                ], sheet)
            self.assertEqual(sum(len(ids) for ids in counts.values()), 80)

    def test_statistics_lists_all_twenty_four_modules_with_a_correct_subtotal(self):
        book, temp = generated_workbook()
        with temp:
            stats = "Test Statistics"
            for number, sheet in enumerate(FEATURE_SHEETS, 1):
                row = 10 + number
                self.assertEqual(book.value(stats, f"C{row}"), book.value(sheet, "B2"))
                self.assertEqual(book.value(stats, f"B{row}"), str(number))
            self.assertEqual(book.value(stats, "H35"), "80")
            self.assertEqual(book.value(stats, "D35"), "80")
            self.assertEqual(book.value(stats, "E35"), "0")
            self.assertEqual(book.value(stats, "F35"), "0")
            self.assertEqual(book.value(stats, "G35"), "0")
            self.assertEqual(book.value(stats, "C35"), "Sub total")
            self.assertEqual(book.value(stats, "C36"), "Round 1 executed")
            self.assertEqual(book.value(stats, "D36"), "80")
            self.assertEqual(book.value(stats, "E36"), "0")
            self.assertEqual(book.value(stats, "F36"), "0")
            self.assertEqual(book.value(stats, "G36"), "0")
            self.assertEqual(book.value(stats, "H36"), "80")
            self.assertEqual(book.value(stats, "C37"), "Round 2 executed")
            self.assertEqual(book.value(stats, "D37"), "80")
            self.assertEqual(book.value(stats, "H37"), "80")
            self.assertEqual(book.value(stats, "C38"), "Round 3 executed")
            self.assertEqual(book.value(stats, "D38"), "80")
            self.assertEqual(book.value(stats, "E38"), "0")
            self.assertEqual(book.value(stats, "F38"), "0")
            self.assertEqual(book.value(stats, "G38"), "0")
            self.assertEqual(book.value(stats, "H38"), "80")
            self.assertEqual(book.value(stats, "C40"), "Test coverage")
            self.assertEqual(book.value(stats, "C41"), "Test successful coverage")
            self.assertAlmostEqual(float(book.value(stats, "E40")), 100.0, places=2)
            self.assertAlmostEqual(float(book.value(stats, "E41")), 100.0, places=2)

if __name__ == "__main__":
    unittest.main()
