import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.cleaner import remove_duplicates, strip_whitespace, drop_empty_rows
from src.normalizer import normalize_phones, normalize_money
from src.merger import concat_files, merge_by_key
from src.io_utils import read_table, save_table


def main():
    input_dir = Path("examples/input")
    output_path = Path("examples/output/orders_merged.csv")

    # 1. Читаем выгрузки заказов (поддерживаются и .csv, и .xlsx)
    order_files = sorted(
        list(input_dir.glob("orders_shop*.csv"))
        + list(input_dir.glob("orders_shop*.xlsx"))
    )
    frames = []

    for file in order_files:
        df = read_table(file)
        df = drop_empty_rows(df)
        df = strip_whitespace(df)
        df["phone"] = normalize_phones(df["phone"])
        df["amount"] = normalize_money(df["amount"])
        frames.append(df)

    # 2. Склеиваем в одну таблицу
    orders = concat_files(frames)
    orders = remove_duplicates(orders)

    # 3. Подтягиваем имена и города из справочника (.xlsx имеет приоритет, если есть)
    ref_xlsx = input_dir / "clients_ref.xlsx"
    ref_csv = input_dir / "clients_ref.csv"
    ref_path = ref_xlsx if ref_xlsx.exists() else ref_csv

    clients = read_table(ref_path)
    clients = strip_whitespace(clients)
    clients["phone"] = normalize_phones(clients["phone"])

    result = merge_by_key(orders, clients, key="phone", how="left")

    # 4. Сохраняем результат (формат определится по расширению output_path)
    save_table(result, output_path)

    print(f"Файлов заказов обработано: {len(order_files)}")
    print(f"Строк после сведения: {len(result)}")
    print(f"Готово: {output_path}")


if __name__ == "__main__":
    main()