import tempfile
import unittest
from pathlib import Path

from csv_audit import audit_csv


class CsvAuditTests(unittest.TestCase):
    def audit(self, content):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.csv"
            path.write_text(content, encoding="utf-8")
            return audit_csv(path)

    def test_missing_duplicates_and_malformed_rows(self):
        result = self.audit("item,qty\ncoffee,2\ncoffee,2\nUNKNOWN, NaN \ntea\n")
        self.assertEqual(result, {"rows": 4, "columns": 2, "malformed_rows": 1,
                                  "duplicate_rows": 1,
                                  "missing_by_column": {"item": 1, "qty": 1}})

    def test_quoted_fields_and_bom(self):
        result = self.audit('\ufeffname,note\n"a,b","two\nlines"\n')
        self.assertEqual(result["rows"], 1)
        self.assertEqual(result["missing_by_column"], {"name": 0, "note": 0})

    def test_invalid_header(self):
        for content in ("", "x,x\n1,2\n", "x, \n1,2\n"):
            with self.subTest(content=content), self.assertRaises(ValueError):
                self.audit(content)
