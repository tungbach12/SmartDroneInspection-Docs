import unittest
from support import REPORTS, assert_word_export
import export_report2


class Report2Tests(unittest.TestCase):
    def test_feature_and_cross_cutting_estimates(self):
        rows = next(b.rows[1:] for b in export_report2.blocks(REPORTS)
                    if b.kind == "table" and "WBS Item" in b.rows[0])
        ids = [f"FE-{n:02d}" for n in range(1, 25)] + [f"CC-{n:02d}" for n in range(1, 5)]
        self.assertEqual([row[1].split()[0] for row in rows[:-1]], ids)
        self.assertEqual(sum(int(row[-1]) for row in rows[:-1]), 208)

    def test_all_management_tables_and_official_format(self):
        result = assert_word_export(self, export_report2)
        self.assertEqual(result["tables"], 9)
        self.assertEqual(result["source_images"], 1)
        self.assertEqual(result["warnings"], [])


if __name__ == "__main__":
    unittest.main()
