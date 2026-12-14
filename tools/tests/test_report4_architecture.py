"""Check the SDD figure sequence and database key descriptions against the schema."""

import re
import unittest
from xml.etree import ElementTree

from support import REPORTS
import export_report4


REPORT = REPORTS / "report-4-software-design-document"
DIAGRAMS = REPORTS.parent / "diagrams"


class ArchitectureTests(unittest.TestCase):
    def test_design_views_are_grouped_by_purpose(self):
        system = (REPORT / "01-system-design.md").read_text(encoding="utf-8")
        database = (REPORT / "02-database-design.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^### (.+)$", system, re.M), [
            "1.1 System Architecture", "1.2 Package Diagram", "1.3 Activity Diagram",
        ])
        images = re.findall(r"!\[.*?\]\(assets/diagrams/([^)]+)\)", system + database)
        self.assertEqual(images[:4], [
            "arch-system-architecture.png", "pkg-backend.png",
            "pkg-web-portal.png", "pkg-mobile-app.png",
        ])
        self.assertEqual([name.split("-")[1] for name in images[4:9]],
                         ["mf1a", "mf1b", "mf2", "mf3", "mf4"])
        self.assertEqual(images[9:], ["smartdrone-physical-erd-compact.png"])
        self.assertEqual(re.findall(r"\*Figure 4\.(\d+) ", system + database),
                         [str(n) for n in range(1, 11)])
        r3_diags = REPORTS / "report-3-software-requirement-specification" / "assets" / "diagrams"
        r4_diags = REPORT / "assets" / "diagrams"
        self.assertFalse((REPORT / "supplementary-design-views.md").exists())
        self.assertFalse(list(r4_diags.glob("erd-logical-*.png")))
        self.assertFalse(list(r4_diags.glob("erd-physical-*.png")))
        self.assertFalse(list(r4_diags.glob("state-*.png")))
        self.assertFalse(list(r3_diags.glob("uc-*.png")))

    def test_dictionary_matches_primary_and_foreign_keys(self):
        dbml = (DIAGRAMS / "smartdrone-physical-erd.dbml").read_text(encoding="utf-8")
        database = (REPORT / "02-database-design.md").read_text(encoding="utf-8")
        tables = dict(re.findall(r"^Table (\w+) \{([^}]+)", dbml, re.M))
        entries = re.findall(r"^\| \d+ \| `(\w+)` \| (.+) \|$", database, re.M)
        self.assertCountEqual([name for name, _ in entries], tables.keys())
        for name, entry in entries:
            with self.subTest(table=name):
                pk = re.search(r"^  (\w+) \S+ \[pk\]", tables[name], re.M)[1]
                self.assertIn(f"Primary key: `{pk}`", entry)
                expected = re.findall(rf"^Ref: {name}\.(.+?) [>?-]+ (.+)$", dbml, re.M)
                keys = entry.split("Foreign keys: ")[1]
                groups = re.findall(r"((?:`[^`]+`(?:, )?)+) to `([^`]+)`", keys)
                actual = [(field, target) for fields, target in groups
                          for field in re.findall(r"`([^`]+)`", fields)]
                self.assertCountEqual(actual, expected)

    def test_physical_erd_diagram_and_drawio_match_schema(self):
        self.assertTrue((REPORT / "assets" / "diagrams" / "smartdrone-physical-erd-compact.png").is_file())
        doc = ElementTree.parse(DIAGRAMS / "smartdrone-erd-diagrams.drawio")
        self.assertEqual([d.get("id") for d in doc.getroot().findall("diagram")], ["sdi-erd-business"])

    def test_business_erd_matches_the_srs_entity_list(self):
        folder = REPORTS / "report-3-software-requirement-specification"
        srs = (folder / "03-functional-requirements.md").read_text(encoding="utf-8")
        section = srs.split("##### 3.1.5.1 ")[1].split("### 3.2 ")[0]
        entities = re.findall(r"^\| \d+ \| ([^|]+?) \|", section, re.M)
        doc = ElementTree.parse(DIAGRAMS / "smartdrone-erd-diagrams.drawio")
        diagram = doc.find("./diagram[@id='sdi-erd-business']")
        names = {c.get("id"): c.get("value") for c in diagram.findall(".//mxCell[@vertex='1']")}
        self.assertCountEqual(entities, names.values())
        edges = diagram.findall(".//mxCell[@edge='1']")
        self.assertEqual({e.get(key) for e in edges for key in ("source", "target")}, set(names))
        relationships = {(names[e.get("source")], names[e.get("target")]) for e in edges}
        for channel in ("Order", "Partner", "Inspection"):
            self.assertIn((f"{channel} Chat Message", f"{channel} Chat Attachment"), relationships)
