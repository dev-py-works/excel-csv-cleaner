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


def main():
    input_path = Path("examples/input/clients_raw.csv")
    output_path = Path("examples/output/clients_clean.csv")

    df = pd.read_csv(input_path)
    print(f"Строк до чистки: {len(df)}")

    df = drop_empty_rows(df)
    df = strip_whitespace(df)

    df["name"] = normalize_names(df["name"])
    df["phone"] = normalize_phones(df["phone"])
    df["birth_date"] = normalize_dates(df["birth_date"])
    df["last_order_sum"] = normalize_money(df["last_order_sum"])

    df = remove_duplicates(df)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")
    print(f"Строк после чистки: {len(df)}")
    print(f"Готово: {output_path}")


if __name__ == "__main__":
    main()