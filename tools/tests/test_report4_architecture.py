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
        self.assertEqual([name.split("-")[1] for name in images[4:-1]],
                         ["mf1a", "mf1b", "mf2", "mf3", "mf4"])
        self.assertEqual(images[-1], "erd-physical-delivery.png")
        self.assertEqual(re.findall(r"\*Figure 4\.(\d+) ", system + database),
                         [str(n) for n in range(1, 11)])
        supplement = REPORT / "supplementary-design-views.md"
        self.assertNotIn(supplement.relative_to(REPORTS).as_posix(), export_report4.SOURCES)
        self.assertEqual(supplement.read_text(encoding="utf-8").count("assets/diagrams/state-"), 9)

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

    def test_physical_connectors_follow_database_references(self):
        schema = (DIAGRAMS / "smartdrone-physical-erd.dbml").read_text(encoding="utf-8")
        doc = ElementTree.parse(DIAGRAMS / "smartdrone-erd-diagrams.drawio")
        diagram = doc.find("./diagram[@id='sdi-physical-delivery']")
        edges = diagram.findall(".//mxCell[@edge='1']")
        self.assertTrue(edges)
        for edge in edges:
            parent, child = (diagram.find(f".//mxCell[@id='{edge.get(key)}']").get("value")
                             for key in ("source", "target"))
            self.assertRegex(schema, rf"Ref: {child}\.\w+ [>?-]+ {parent}\.")
