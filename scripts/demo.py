import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.cleaner import remove_duplicates, strip_whitespace, drop_empty_rows


def main():
    input_path = Path("examples/input/clients_raw.csv")
    output_path = Path("examples/output/clients_clean.csv")

    df = pd.read_csv(input_path)
    print(f"Строк до чистки: {len(df)}")

    df = strip_whitespace(df)
    df = remove_duplicates(df)
    df = drop_empty_rows(df)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")
    print(f"Строк после чистки: {len(df)}")
    print(f"Готово: {output_path}")


if __name__ == "__main__":
    main()