import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.cleaner import remove_duplicates, strip_whitespace, drop_empty_rows
from src.normalizer import normalize_phones, normalize_money
from src.merger import concat_files, merge_by_key


def main():
    input_dir = Path("examples/input")
    output_path = Path("examples/output/orders_merged.csv")

    # 1. читаем выгрузки заказов
    order_files = sorted(input_dir.glob("orders_shop*.csv"))
    frames = []

    for file in order_files:
        df = pd.read_csv(file)
        df = drop_empty_rows(df)
        df = strip_whitespace(df)
        df["phone"] = normalize_phones(df["phone"])
        df["amount"] = normalize_money(df["amount"])
        frames.append(df)

    # 2. склеиваем в одну таблицу
    orders = concat_files(frames)
    orders = remove_duplicates(orders)

    # 3. подтягиваем имена и города из справочника
    clients = pd.read_csv(input_dir / "clients_ref.csv")
    clients = strip_whitespace(clients)
    clients["phone"] = normalize_phones(clients["phone"])

    result = merge_by_key(orders, clients, key="phone", how="left")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"Файлов заказов обработано: {len(order_files)}")
    print(f"Строк после сведения: {len(result)}")
    print(f"Готово: {output_path}")


if __name__ == "__main__":
    main()