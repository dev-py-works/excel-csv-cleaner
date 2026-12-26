import pandas as pd


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Убирает полные дубли строк."""
    return df.drop_duplicates()


def strip_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    """Убирает лишние пробелы по краям во всех текстовых колонках."""
    df = df.copy()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()
    return df


def drop_empty_rows(df: pd.DataFrame, threshold: float = 0.9) -> pd.DataFrame:
    """Удаляет строки, где пусто больше чем threshold доли колонок."""
    return df.dropna(thresh=int(len(df.columns) * (1 - threshold)))