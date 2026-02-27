"""Parse and validate Excel files with participant data."""

import pandas as pd
from io import BytesIO
from typing import Optional


REQUIRED_COLUMNS = {"Name"}
PLACEHOLDER_COLUMNS = {"Name", "Email", "Event", "Date", "CustomText"}
DEFAULT_COLUMN_MAP = {"Name": "{{NAME}}", "Email": "{{EMAIL}}", "Event": "{{EVENT}}", "Date": "{{DATE}}", "CustomText": "{{CUSTOM}}"}


def parse_excel(file: bytes) -> pd.DataFrame:
    """Parse Excel file and return DataFrame."""
    return pd.read_excel(BytesIO(file), engine="openpyxl")


def validate_columns(df: pd.DataFrame) -> tuple[bool, list[str]]:
    """
    Validate required columns exist. Column names are case-insensitive.
    Returns (is_valid, list of missing columns).
    """
    cols_lower = {c.strip(): c for c in df.columns}
    missing = []
    for req in REQUIRED_COLUMNS:
        if req.lower() not in {k.lower() for k in cols_lower.keys()}:
            missing.append(req)
    return len(missing) == 0, missing


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize column names (strip whitespace, standardize case for known columns)."""
    df = df.copy()
    rename = {}
    for col in df.columns:
        stripped = col.strip()
        for known in PLACEHOLDER_COLUMNS:
            if known.lower() == stripped.lower():
                rename[col] = known
                break
    df = df.rename(columns=rename)
    return df


def get_participants(file: bytes) -> tuple[Optional[pd.DataFrame], Optional[str]]:
    """
    Parse Excel, validate, and return (DataFrame, None) or (None, error_message).
    """
    try:
        df = parse_excel(file)
    except Exception as e:
        return None, f"Could not parse Excel: {e}"

    df = normalize_columns(df)
    valid, missing = validate_columns(df)
    if not valid:
        return None, f"Missing required columns: {', '.join(missing)}"

    # Drop rows with missing Name (Email is optional)
    df = df.dropna(subset=["Name"])
    df = df[df["Name"].astype(str).str.strip() != ""]

    if df.empty:
        return None, "No valid rows (Name must be non-empty)"

    return df, None


def row_to_placeholders(row: pd.Series) -> dict[str, str]:
    """Convert a row to placeholder values for template rendering."""
    out = {}
    for col in PLACEHOLDER_COLUMNS:
        if col in row.index and pd.notna(row.get(col)):
            out[DEFAULT_COLUMN_MAP[col]] = str(row[col]).strip()
        else:
            out[DEFAULT_COLUMN_MAP[col]] = ""
    return out
