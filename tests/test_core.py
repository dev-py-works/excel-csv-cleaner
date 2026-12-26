import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.cleaner import remove_duplicates, strip_whitespace, drop_empty_rows
from src.normalizer import normalize_names, normalize_phones, normalize_dates, normalize_money
from src.merger import concat_files, merge_by_key


class TestCleaner(unittest.TestCase):
    def test_remove_duplicates(self):
        df = pd.DataFrame({"a": [1, 1, 2]})
        self.assertEqual(len(remove_duplicates(df)), 2)

    def test_strip_whitespace(self):
        df = pd.DataFrame({"name": ["  иван ", "пётр  "]})
        out = strip_whitespace(df)
        self.assertEqual(out["name"].tolist(), ["иван", "пётр"])

    def test_drop_empty_rows(self):
        df = pd.DataFrame({"a": [1, None], "b": [2, None]})
        self.assertEqual(len(drop_empty_rows(df)), 1)


class TestNormalizer(unittest.TestCase):
    def test_names(self):
        s = pd.Series(["  иван  ПЕТРОВ "])
        self.assertEqual(normalize_names(s).iloc[0], "Иван Петров")

    def test_phones(self):
        s = pd.Series(["+7 (999) 123-45-67", "89991234568"])
        self.assertEqual(normalize_phones(s).tolist(), ["79991234567", "79991234568"])

    def test_dates(self):
        s = pd.Series(["05.01.1990", "1992/03/15"])
        self.assertEqual(normalize_dates(s).tolist(), ["1990-01-05", "1992-03-15"])

    def test_money(self):
        s = pd.Series(["1 200,50 ₽", "850.00"])
        self.assertEqual(normalize_money(s).tolist(), [1200.5, 850.0])


class TestMerger(unittest.TestCase):
    def test_concat(self):
        df1 = pd.DataFrame({"a": [1]})
        df2 = pd.DataFrame({"a": [2]})
        self.assertEqual(len(concat_files([df1, df2])), 2)

    def test_merge_by_key(self):
        left = pd.DataFrame({"phone": ["79991234567"], "amount": [100]})
        right = pd.DataFrame({"phone": ["79991234567"], "name": ["Иван"]})
        out = merge_by_key(left, right, "phone")
        self.assertEqual(out["name"].iloc[0], "Иван")


if __name__ == "__main__":
    unittest.main()