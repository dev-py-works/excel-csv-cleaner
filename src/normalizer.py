import re
import pandas as pd


def normalize_names(series: pd.Series) -> pd.Series:
    """'  иван  ПЕТРОВ ' -> 'Иван Петров'"""
    def clean(val):
        if pd.isna(val):
            return val
        s = " ".join(str(val).strip().split())
        return s.title()

    return series.apply(clean)


def normalize_phones(series: pd.Series) -> pd.Series:
    """+7 (999) 123-45-67 / 89991234568 -> 79991234567"""
    def clean(val):
        if pd.isna(val):
            return val
        digits = re.sub(r"\D", "", str(val))
        if len(digits) == 11 and digits.startswith("8"):
            digits = "7" + digits[1:]
        elif len(digits) == 10:
            digits = "7" + digits
        return digits if len(digits) == 11 else str(val).strip()

    return series.apply(clean)


def normalize_dates(series: pd.Series) -> pd.Series:
    """05.01.1990 / 1992/03/15 -> 1990-01-05 / 1992-03-15"""
    def clean(val):
        if pd.isna(val) or str(val).strip() == "":
            return val
        s = str(val).strip()
        if re.match(r"^\d{4}[-/.]\d{1,2}[-/.]\d{1,2}$", s):
            parsed = pd.to_datetime(s, yearfirst=True, errors="coerce")
        else:
            parsed = pd.to_datetime(s, dayfirst=True, errors="coerce")
        return parsed.strftime("%Y-%m-%d") if pd.notna(parsed) else None

    return series.apply(clean)


def normalize_money(series: pd.Series) -> pd.Series:
    """'1 200,50 ₽' -> 1200.5"""
    def clean(val):
        if pd.isna(val):
            return val
        s = str(val)
        s = s.replace("\xa0", "").replace(" ", "")
        s = s.replace("₽", "").replace("руб.", "").replace("руб", "")
        s = s.replace(",", ".")
        try:
            return float(s)
        except ValueError:
            return None

    return series.apply(clean)