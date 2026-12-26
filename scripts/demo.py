import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.cleaner import remove_duplicates, strip_whitespace, drop_empty_rows
from src.normalizer import (
    normalize_names,
    normalize_phones,
    normalize_dates,
    normalize_money,
)
from src.reporter import build_report, save_report, print_report


def main():
    input_path = Path("examples/input/clients_raw.csv")
    output_path = Path("examples/output/clients_clean.csv")

    df = pd.read_csv(input_path)
    rows_before = len(df)

    df_no_empty = drop_empty_rows(df)
    empty_dropped = rows_before - len(df_no_empty)

    df_clean = strip_whitespace(df_no_empty)

    df_clean["name"] = normalize_names(df_clean["name"])
    df_clean["phone"] = normalize_phones(df_clean["phone"])
    df_clean["birth_date"] = normalize_dates(df_clean["birth_date"])
    df_clean["last_order_sum"] = normalize_money(df_clean["last_order_sum"])

    df_final = remove_duplicates(df_clean)
    dupes_removed = len(df_clean) - len(df_final)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df_final.to_csv(output_path, index=False, encoding="utf-8-sig")

    report = build_report(
        rows_before=rows_before,
        rows_after=len(df_final),
        dupes_removed=dupes_removed,
        empty_dropped=empty_dropped,
        normalized_cols=["name", "phone", "birth_date", "last_order_sum"],
    )
    print_report(report)
    save_report(report, "examples/output/report.json")


if __name__ == "__main__":
    main()