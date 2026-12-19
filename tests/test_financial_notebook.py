import json
import unittest
from pathlib import Path

try:
    import pandas as pd
except ImportError:
    pd = None

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "Finanicial Transactions Cleaning" / "Datacleaning3.ipynb"


@unittest.skipIf(pd is None, "pandas is required for financial notebook tests")
class FinancialNotebookTests(unittest.TestCase):
    def numeric_cleaning(self, data):
        notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
        cell = next(c for c in notebook["cells"] if c.get("id") == "financial-numeric-cleaning")
        exec(compile("".join(cell["source"]), str(NOTEBOOK), "exec"),
             {"pd": pd, "data": data})

    def test_independent_medians_and_preserve_observed_values(self):
        frame = pd.DataFrame({"Price": ["$20", "$100", "bad", None],
                              "Quantity": ["2", "6", None, "UNKNOWN"]})
        self.numeric_cleaning(frame)
        self.assertEqual(frame["Price"].tolist(), [20, 100, 60, 60])
        self.assertEqual(frame["Quantity"].tolist(), [2, 6, 4, 4])

    def test_rejects_no_finite_observations(self):
        frame = pd.DataFrame({"Price": [None, "bad"], "Quantity": [1, 2]})
        with self.assertRaisesRegex(ValueError, "Price has no finite"):
            self.numeric_cleaning(frame)

    def test_nonfinite_values_use_column_median(self):
        frame = pd.DataFrame({"Price": [5, float("inf")],
                              "Quantity": [7, float("-inf")]})
        self.numeric_cleaning(frame)
        self.assertEqual(frame["Price"].tolist(), [5, 5])
        self.assertEqual(frame["Quantity"].tolist(), [7, 7])

    def test_committed_dataset(self):
        path = NOTEBOOK.parent / "dirty_financial_transactions.csv"
        frame = pd.read_csv(path).replace(["ERROR", "UNKNOWN"], float("nan")).drop_duplicates()
        missing = frame["Quantity"].isna()
        expected = frame["Quantity"].median()
        self.numeric_cleaning(frame)
        self.assertFalse(frame[["Price", "Quantity"]].isna().any().any())
        self.assertTrue((frame.loc[missing, "Quantity"] == expected).all())
