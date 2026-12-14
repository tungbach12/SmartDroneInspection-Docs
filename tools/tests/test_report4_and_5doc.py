import tempfile
import unittest
from pathlib import Path

from support import OFFICIAL, REPORTS, assert_word_export, original
import export_project_tracking
import export_report4
import export_report5_doc
from report_ooxml import Package, Spreadsheet, WordDocument, children, descendants


class Report4And5DocTests(unittest.TestCase):
    def test_report4_sdd_exports_with_embedded_diagrams_and_tables(self):
        result = assert_word_export(self, export_report4)
        blocks = export_report4.blocks(REPORTS)
        self.assertEqual(result["tables"], sum(block.kind == "table" for block in blocks))
        self.assertEqual(result["source_images"], sum(block.kind == "image" for block in blocks))
        self.assertFalse(any("Mermaid" in w for w in result["warnings"]))

    def test_report4_tables_follow_architecture_figures_and_use_school_format(self):
        template = original(OFFICIAL, export_report4.TEMPLATE_NAME)
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / export_report4.TEMPLATE_NAME
            export_report4.export(template, REPORTS, output)
            package = Package(output)
            document = package.xml("word/document.xml")
            settings = package.xml("word/settings.xml")

        compression = descendants(settings, "doNotAutoCompressPictures")
        self.assertEqual(compression[0].getAttribute("w:val"), "true")

        body = children(descendants(document, "body")[0])
        history = next(i for i, node in enumerate(body)
                       if node.localName == "p" and WordDocument.text(node) == "I. Record of Changes")
        self.assertEqual(body[history - 1].localName, "sdt")
        self.assertTrue(descendants(body[history], "pageBreakBefore"))
        mid_body_breaks = [
            WordDocument.text(node) for node in body[history + 1:]
            if node.localName == "p"
            and descendants(node, "pageBreakBefore")
            and WordDocument.text(node) != "II. Software Design Document"
        ]
        self.assertEqual(mid_body_breaks, [])
        tables = [node for node in body if node.localName == "tbl"]
        blocks = export_report4.blocks(REPORTS)
        self.assertEqual(len(tables), sum(block.kind == "table" for block in blocks))
        for table in tables:
            header, *data = children(table, "tr")
            fills = [cell.getAttribute("w:fill") for cell in descendants(header, "shd")]
            self.assertEqual(fills, ["FFE8E1"] * len(children(header, "tc")))
            self.assertTrue(descendants(header, "tblHeader"))
            for row in data:
                self.assertFalse(descendants(row, "shd"))
                for paragraph in descendants(row, "p"):
                    self.assertEqual(len(children(paragraph, "pPr")), 1)
                    self.assertNotIn("comment", [s.getAttribute("w:val")
                                                 for s in descendants(paragraph, "pStyle")])

        captions = [(i, node) for i, node in enumerate(body) if node.localName == "p"
                    and WordDocument.text(node).startswith("Figure 4.")]
        source_images = sum(block.kind == "image" for block in blocks)
        self.assertEqual(len(captions), source_images)
        self.assertEqual(sum(len(descendants(node, "drawing")) for node in body[history:]),
                         source_images)
        for number, (i, caption) in enumerate(captions, 1):
            self.assertTrue(WordDocument.text(caption).startswith(f"Figure 4.{number} "))
            self.assertEqual(len(descendants(body[i - 1], "drawing")), 1)
            self.assertFalse(WordDocument.text(caption).endswith("*"))
            self.assertEqual(descendants(caption, "jc")[0].getAttribute("w:val"), "center")
            self.assertTrue(descendants(body[i - 1], "keepNext"))
        for i, caption in captions[:4]:
            table = body[i + 2]
            self.assertEqual(table.localName, "tbl", WordDocument.text(caption))
            widths = [int(col.getAttribute("w:w")) for col in descendants(table, "gridCol")]
            self.assertEqual(sum(widths), 9350)
            self.assertEqual(max(widths), widths[-1])

    def test_report4_each_feature_has_design_views_and_verification(self):
        blocks = export_report4.blocks(REPORTS)
        self.assertEqual(
            [b.text for b in blocks if b.kind == "heading" and b.level == 2],
            ["1. System Design", "2. Database Design", "3. Detailed Design"],
        )
        detailed = next(i for i, b in enumerate(blocks) if b.kind == "heading"
                        and b.text == "3. Detailed Design")
        self.assertTrue(any(b.kind == "paragraph" and "Report 5 Test Report workbook" in b.text
                            for b in blocks[detailed + 1:]))
        feature_starts = [i for i, b in enumerate(blocks) if b.kind == "heading"
                          and b.level == 3 and " FE-" in b.text]
        self.assertEqual(len(feature_starts), 24)
        for feature, (start, end) in enumerate(zip(feature_starts, feature_starts[1:] + [len(blocks)]), 1):
            design = blocks[start:end]
            prefix = f"3.{feature}."
            headings = [b.text.removeprefix(prefix) for b in design
                        if b.kind == "heading" and b.text.startswith(prefix)]
            self.assertEqual(headings[0], "1 Class Diagram")
            self.assertTrue(headings[1].startswith("2 ") and "Sequence" in headings[1])
            self.assertFalse(any(block.kind == "table" for block in design))
            self.assertTrue(design[0].text.startswith(f"3.{feature} FE-{feature:02d} "))
            self.assertEqual([heading.split(" ", 1)[0] for heading in headings],
                             [str(index) for index in range(1, len(headings) + 1)])
            for image, block in enumerate(design):
                if block.kind != "image":
                    continue
                self.assertEqual(design[image - 1].kind, "heading")
                self.assertEqual(design[image + 1].kind, "caption")

    def test_report5_documentation_preserves_merged_header_table_and_styles(self):
        result = assert_word_export(self, export_report5_doc)
        tables = [b for b in export_report5_doc.blocks(REPORTS) if b.kind == "table"]
        self.assertEqual(result["tables"], len(tables))
        self.assertTrue(any(t.rows[0] == ["Type of Tests", "Unit", "Integration", "System", "Acceptance"] for t in tables))
        self.assertTrue(result["format_parts_preserved"])

    def test_project_tracking_workbook_populates_all_four_sheets(self):
        template = original(OFFICIAL, export_project_tracking.TEMPLATE_NAME)
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / export_project_tracking.TEMPLATE_NAME
            result = export_project_tracking.export(template, REPORTS, output)
            self.assertTrue(result["format_parts_preserved"])
            self.assertEqual(result["wbs_items"], 24)
            self.assertEqual(result["issues"], 2)
            self.assertEqual(result["defects"], 5)
            self.assertEqual(result["qa_items"], 3)
            book = Spreadsheet(output)
            self.assertEqual(book.value("WBS", "B8"), "Account Authentication, OTP & 4-Role Access Control")
            self.assertEqual([book.value("WBS", f"C{row}") for row in range(8, 32)],
                             [f"FE-{n:02d}" for n in range(1, 25)])
            self.assertEqual(book.value("Defects", "F4"), "Closed")


if __name__ == "__main__":
    unittest.main()
