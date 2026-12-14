import unittest
from itertools import pairwise
from pathlib import Path
from support import OFFICIAL, REPORTS, assert_word_export
import export_report3


class Report3Tests(unittest.TestCase):
    def test_six_sections_and_source_diagrams_are_not_lost(self):
        self.assertEqual(len(export_report3.SOURCES), 6)
        result = assert_word_export(self, export_report3)
        self.assertGreater(result["tables"], 9)
        self.assertFalse(any("Mermaid" in warning for warning in result["warnings"]))

    def test_section_order_is_explicit(self):
        headings = [b.text for b in export_report3.blocks(REPORTS) if b.kind == "heading"]
        self.assertLess(headings.index("I. Record of Changes"), headings.index("II. Software Requirement Specification"))

    def test_feature_screens_stay_with_their_captions(self):
        screen_pairs = [
            (image, caption)
            for image, caption in pairwise(export_report3.blocks(REPORTS))
            if image.kind == "image" and image.text.startswith("assets/screens/")
        ]
        self.assertEqual(len(screen_pairs), 54)
        for image, caption in screen_pairs:
            with self.subTest(image=image.text):
                self.assertTrue(image.keep_with_next)
                self.assertEqual(caption.kind, "paragraph")
                self.assertTrue(caption.text.lstrip("*").startswith("Figure 3."))

    def test_function_sections_and_entity_numbers(self):
        blocks = export_report3.blocks(REPORTS)
        features = [
            b.text for b in blocks
            if b.kind == "heading" and b.level == 3 and b.text.startswith("3.") and "FE-" in b.text
        ]
        self.assertEqual(len(features), 24)
        for number, text in enumerate(features, 1):
            self.assertTrue(text.startswith(f"3.{number + 1} `FE-{number:02d}`"), text)
        entities = next(b.rows[1:] for b in blocks if b.kind == "table"
                        and len(b.rows) > 1 and b.rows[1][1] == "User Account")
        self.assertEqual([row[0] for row in entities], [str(n) for n in range(1, len(entities) + 1)])

    def test_all_tables_use_dxa_widths_and_balanced_columns(self):
        from tempfile import TemporaryDirectory
        from export_common import original
        from report_ooxml import Package, descendants

        template = original(OFFICIAL, export_report3.TEMPLATE_NAME)
        with TemporaryDirectory() as temp:
            output = Path(temp) / export_report3.TEMPLATE_NAME
            export_report3.export(template, REPORTS, output)
            document = Package(output).xml("word/document.xml")
            for table in descendants(document, "tbl"):
                grid_cols = [int(c.getAttribute("w:w") or 0) for c in descendants(table, "gridCol")]
                self.assertTrue(grid_cols, "every table must define tblGrid columns")
                self.assertGreaterEqual(grid_cols[-1], 1100, f"crushed final column in {grid_cols}")
                for tcw in descendants(table, "tcW"):
                    self.assertNotEqual(tcw.getAttribute("w:type"), "pct")


if __name__ == "__main__":
    unittest.main()
