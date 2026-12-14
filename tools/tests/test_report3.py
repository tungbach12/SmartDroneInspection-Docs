import unittest
import xml.etree.ElementTree as ET
import re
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
        self.assertEqual(len(screen_pairs), 74)
        images = {image.text for image, _ in screen_pairs}
        folder = REPORTS / "report-3-software-requirement-specification"
        self.assertEqual(images, {p.relative_to(folder).as_posix()
                                  for p in (folder / "assets/screens").glob("*.png")})
        for image, caption in screen_pairs:
            with self.subTest(image=image.text):
                self.assertTrue(image.keep_with_next)
                self.assertEqual(caption.kind, "paragraph")
                self.assertTrue(caption.text.lstrip("*").startswith("Figure 3."))

    def test_use_cases_match_the_actor_diagram(self):
        folder = REPORTS / "report-3-software-requirement-specification"
        requirements = (folder / "02-user-requirements.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| (UC-\d{2}) \|", requirements, re.M)
        self.assertEqual(rows, [f"UC-{n:02d}" for n in range(1, 22)])
        diagram = ET.parse(REPORTS.parent / "diagrams/smartdrone-use-case-diagrams.drawio")
        overview = diagram.find("diagram[@id='sdi-use-case-overview']")
        labels = {c.get("id"): c.get("value", "") for c in overview.iter("mxCell")}
        cases = {f"uc{n:02d}": f"UC-{n:02d}" for n in range(1, 22)}
        for cell_id, uc_id in cases.items():
            with self.subTest(uc_id=uc_id):
                self.assertIn(cell_id, labels)
                self.assertTrue(labels[cell_id].strip())
                self.assertIsNone(re.search(r"UC-\d{2}", labels[cell_id]))
        links = {(labels[c.get("source")], cases[c.get("target")])
                 for c in overview.findall(".//mxCell[@edge='1']")
                 if c.get("source") not in cases and c.get("target") in cases}
        self.assertEqual({case for _, case in links}, set(rows))
        self.assertIn(("Partner applicant", "UC-05"), links)
        self.assertIn(("Manager", "UC-17"), links)
        self.assertNotIn(("Admin", "UC-17"), links)
        self.assertIn(("Inspector", "UC-10"), links)
        self.assertNotIn(("Manager", "UC-10"), links)

    def test_screen_flows_precede_screen_descriptions_and_erd_precedes_entities(self):
        folder = REPORTS / "report-3-software-requirement-specification"
        srs = (folder / "03-functional-requirements.md").read_text(encoding="utf-8")
        flows = srs.split("#### 3.1.1 Screens Flow")[1].split("#### 3.1.2")[0]
        self.assertEqual(re.findall(r"assets/diagrams/screen-([a-z-]+)\.png", flows),
                         ["admin", "manager", "customer", "inspector", "customer-mobile"])
        self.assertLess(srs.index("#### 3.1.5 "), srs.index("erd-business.png"))
        self.assertLess(srs.index("erd-business.png"), srs.index("##### 3.1.5.1 "))
        numbers = re.findall(r"^\*Figure 3\.(\d+) ", srs, re.M)
        self.assertEqual(numbers, [str(n) for n in range(1, 81)])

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

    def test_each_feature_has_requirements_screens_design_and_traceability(self):
        root = REPORTS / "report-3-software-requirement-specification"
        srs = (root / "03-functional-requirements.md").read_text(encoding="utf-8")
        appendix = (root / "05-requirement-appendix.md").read_text(encoding="utf-8")
        design = (REPORTS / "report-4-software-design-document" / "03-detailed-design.md").read_text(encoding="utf-8")
        requirements = re.split(r"(?m)^### 3\.\d+ ", srs)[2:]
        views = re.split(r"(?m)^### 3\.\d+ ", design)[1:]
        self.assertEqual(len(requirements), 24)
        self.assertEqual(len(views), 24)
        for number, (section, view) in enumerate(zip(requirements, views), 1):
            feature = f"FE-{number:02d}"
            with self.subTest(feature=feature):
                self.assertTrue(section.startswith(f"`{feature}`"))
                for label in ("Function trigger", "Actors", "Function description", "Screen layout",
                              "Function Details", "Normal cases", "Abnormal cases"):
                    self.assertIn(f"**{label}**", section)
                self.assertLess(section.index("](assets/screens/"), section.index("**Function trigger**"))
                self.assertTrue(view.startswith(feature))
                self.assertIn(f"##### 3.{number}.1.3 Class Specifications", view)
                self.assertIn(f"cls-fe-{number:02d}", view)
                self.assertIn(f"seq-fe-{number:02d}", view)
                rows = [line for line in appendix.splitlines() if line.startswith(f"| `{feature}` |")]
                self.assertEqual(len(rows), 1)
                self.assertIn(f"§3.{number + 1} |", rows[0])
                self.assertRegex(rows[0], r"UC-\d{2}")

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
