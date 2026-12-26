import pandas as pd
import math


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Убирает полные дубли строк."""
    return df.drop_duplicates()


def strip_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    """Убирает лишние пробелы по краям, не ломая пустые значения."""
    df = df.copy()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)
    return df


def drop_empty_rows(df: pd.DataFrame, threshold: float = 0.9) -> pd.DataFrame:
    """Удаляет строки, где пусто больше чем threshold доли колонок."""
    min_filled = max(1, math.ceil(len(df.columns) * (1 - threshold)))
    return df.dropna(thresh=min_filled)