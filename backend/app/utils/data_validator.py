"""
Data validation and file parsing utilities
"""

import pandas as pd
from fastapi import UploadFile
import io


async def parse_uploaded_file(file: UploadFile) -> pd.DataFrame:
    """Parse uploaded CSV or Excel file into a DataFrame"""
    content = await file.read()
    filename = file.filename.lower()

    if filename.endswith('.csv'):
        try:
            df = pd.read_csv(io.BytesIO(content), encoding='utf-8')
        except UnicodeDecodeError:
            df = pd.read_csv(io.BytesIO(content), encoding='latin-1')
    elif filename.endswith(('.xlsx', '.xls')):
        df = pd.read_excel(io.BytesIO(content))
    else:
        raise ValueError("Unsupported file format. Please upload CSV or Excel files.")

    return df


def validate_dataset(df: pd.DataFrame) -> dict:
    """Validate that the dataset has required columns and data"""
    errors = []

    if len(df) == 0:
        errors.append("Dataset is empty")
        return {"valid": False, "errors": errors}

    if len(df.columns) < 2:
        errors.append("Dataset must have at least 2 columns")

    # Check for text columns (title/abstract)
    text_cols = []
    for col in df.columns:
        col_lower = col.lower().strip()
        if any(k in col_lower for k in ['title', 'abstract', 'summary', 'description', 'text', 'name']):
            text_cols.append(col)

    if not text_cols:
        # Check if any column has string data
        str_cols = [col for col in df.columns if df[col].dtype == 'object']
        if not str_cols:
            errors.append("No text columns found. Need at least a title or abstract column.")

    # Warn but don't fail on missing year/category
    warnings = []
    year_found = any(
        any(k in col.lower() for k in ['year', 'date', 'publish'])
        for col in df.columns
    )
    if not year_found:
        warnings.append("No year/date column detected. Temporal analysis will be limited.")

    cat_found = any(
        any(k in col.lower() for k in ['category', 'categories', 'subject', 'field', 'domain'])
        for col in df.columns
    )
    if not cat_found:
        warnings.append("No category column detected. Category analysis will be skipped.")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "columns": list(df.columns),
        "row_count": len(df),
        "text_columns": text_cols
    }
