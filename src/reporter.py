import json
from pathlib import Path


def build_report(
    rows_before: int,
    rows_after: int,
    dupes_removed: int,
    empty_dropped: int,
    normalized_cols: list[str],
) -> dict:
    return {
        "rows_before": rows_before,
        "rows_after": rows_after,
        "dupes_removed": dupes_removed,
        "empty_dropped": empty_dropped,
        "normalized_columns": normalized_cols,
    }


def save_report(report: dict, path: str | Path = "report.json") -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)


def print_report(report: dict) -> None:
    print("=== Отчёт о чистке ===")
    print(f"Строк до:      {report['rows_before']}")
    print(f"Строк после:   {report['rows_after']}")
    print(f"Дублей убрано: {report['dupes_removed']}")
    print(f"Пустых убрано: {report['empty_dropped']}")
    print(f"Нормализовано: {', '.join(report['normalized_columns']) or '—'}")