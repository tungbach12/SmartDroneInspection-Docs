"""Check defense report placement independently of Word pagination."""
import unittest

from support import OFFICIAL, REPORTS, original
import export_report7
from report_ooxml import WordDocument, descendants, text_of


class DefenseLayoutTests(unittest.TestCase):
    def test_indexes_and_sequences(self):
        body = list(export_report7.numbered_body(REPORTS))
        self.assertEqual([b.text for b in body if b.kind in {"heading", "index"}][:6], [
            "List of Tables", "Table", "List of Figures", "Figure",
            "Acknowledgement", "Definition and Acronyms"])
        document = WordDocument(original(OFFICIAL, export_report7.TEMPLATE_NAME))
        for block in (body[1], body[3]):
            field = document.reference_field(block)
            self.assertEqual(text_of(descendants(field, "instrText")[0]).strip(),
                             rf'TOC \h \z \c "{block.text}"')
        for kind, label in (("image", "Figure"), ("table", "Table")):
            objects = [i for i, b in enumerate(body) if b.kind == kind]
            self.assertGreater(len(objects), 100)
            for number, i in enumerate(objects, 1):
                caption = body[i + 1]
                self.assertEqual(caption.kind, "caption")
                self.assertTrue(caption.text.startswith(f"{label} {number}: "))
                field = document.reference_field(caption)
                self.assertIn(f"SEQ {label} ", text_of(descendants(field, "instrText")[0]))
                self.assertEqual(document.text(field), caption.text)

    def test_ordered_steps_restart_in_word(self):
        document = WordDocument(original(OFFICIAL, export_report7.TEMPLATE_NAME))
        document.list_paragraph("First operation", kind="ordered", restart=True)
        document.list_paragraph("Next operation", kind="ordered", restart=True)
        for number in descendants(document.numbering, "num")[-2:]:
            self.assertEqual(descendants(number, "startOverride")[0].getAttribute("w:val"), "1")

    def test_project_and_test_evidence(self):
        body = list(export_report7.numbered_body(REPORTS))
        text = [b.text for b in body]
        process = text.index("assets/diagrams/proc-agile-scrum.png")
        self.assertLess(text.index("2. Management Approach"), process)
        self.assertLess(process, text.index("2.1 Project Process"))
        start = text.index("5.1 System Testing")
        split = text.index("5.2 Unit Testing")
        self.assertIn("assets/system-testing.png", text[start:split])
        self.assertIn("assets/unit-testing.png", text[split:text.index("VI. Release Package & User Guides")])
