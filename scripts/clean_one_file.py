import argparse
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.cleaner import remove_duplicates, strip_whitespace, drop_empty_rows
from src.normalizer import (
    normalize_names,
    normalize_phones,
    normalize_dates,
    normalize_money,
)
from src.reporter import build_report, save_report, print_report
from src.io_utils import read_table, save_table


PHONE_KEYS = ("phone", "тел", "номер")
DATE_KEYS = ("date", "дат", "birth", "рожден")
MONEY_KEYS = ("sum", "amount", "price", "сумм", "стоим", "цен")
NAME_KEYS = ("name", "фио", "имя", "клиент")


def auto_normalize(df):
    """Автоматически нормализует колонки по названию."""
    normalized = []
    for col in df.columns:
        low = str(col).lower()
        if any(k in low for k in PHONE_KEYS):
            df[col] = normalize_phones(df[col])
            normalized.append(col)
        elif any(k in low for k in DATE_KEYS):
            df[col] = normalize_dates(df[col])
            normalized.append(col)
        elif any(k in low for k in MONEY_KEYS):
            df[col] = normalize_money(df[col])
            normalized.append(col)
        elif any(k in low for k in NAME_KEYS):
            df[col] = normalize_names(df[col])
            normalized.append(col)
    return df, normalized


def main():
    parser = argparse.ArgumentParser(description="Чистка одного Excel/CSV файла")
    parser.add_argument("input", help="Путь к входному файлу (.csv или .xlsx)")
    parser.add_argument("-o", "--output", help="Путь к выходному файлу (необязательно)")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Ошибка: файл не найден: {input_path}")
        sys.exit(1)

    if args.output:
        output_path = Path(args.output)
    else:
        output_path = Path("examples/output") / f"{input_path.stem}_clean{input_path.suffix}"

    df = read_table(input_path)
    rows_before = len(df)

    df = drop_empty_rows(df)
    empty_dropped = rows_before - len(df)

    df = strip_whitespace(df)
    df, normalized_cols = auto_normalize(df)

    before_dupes = len(df)
    df = remove_duplicates(df)
    dupes_removed = before_dupes - len(df)

    save_table(df, output_path)

    report = build_report(
        rows_before=rows_before,
        rows_after=len(df),
        dupes_removed=dupes_removed,
        empty_dropped=empty_dropped,
        normalized_cols=normalized_cols,
    )
    print_report(report)
    save_report(report, output_path.with_name(output_path.stem + "_report.json"))

    print(f"Готово: {output_path}")


if __name__ == "__main__":
    main()