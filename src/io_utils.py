from pathlib import Path
import pandas as pd


def read_table(path: str | Path) -> pd.DataFrame:
    """Читает CSV или Excel по расширению файла."""
    path = Path(path)
    suffix = path.suffix.lower()

    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix in (".xlsx", ".xls"):
        return pd.read_excel(path)
    raise ValueError(f"Неподдерживаемый формат файла: {suffix}")


def save_table(df: pd.DataFrame, path: str | Path) -> None:
    """Сохраняет в CSV или Excel по расширению. Для CSV — utf-8-sig под русский Excel."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    suffix = path.suffix.lower()

    if suffix == ".csv":
        df.to_csv(path, index=False, encoding="utf-8-sig")
    elif suffix in (".xlsx", ".xls"):
        df.to_excel(path, index=False)
    else:
        raise ValueError(f"Неподдерживаемый формат файла: {suffix}")