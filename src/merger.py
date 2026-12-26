import pandas as pd


def concat_files(frames: list[pd.DataFrame]) -> pd.DataFrame:
    """Склеивает несколько однотипных таблиц в одну."""
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True, sort=False)


def merge_by_key(
    left: pd.DataFrame,
    right: pd.DataFrame,
    key: str,
    how: str = "left",
) -> pd.DataFrame:
    """Подтягивает данные из справочника right в основную таблицу left по ключу."""
    left = left.copy()
    right = right.copy()

    # приводим ключ к строке и чистим пробелы, чтобы не было расхождений
    left[key] = left[key].astype(str).str.strip()
    right[key] = right[key].astype(str).str.strip()

    return left.merge(right, on=key, how=how)


def align_columns(df: pd.DataFrame, canonical: list[str]) -> pd.DataFrame:
    """Оставляет только нужные колонки в нужном порядке, недостающие добавляет пустыми."""
    df = df.copy()
    for col in canonical:
        if col not in df.columns:
            df[col] = None
    return df[canonical]