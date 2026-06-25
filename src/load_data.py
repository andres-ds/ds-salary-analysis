# =============================================================
# SECTION 2 — DATA LOADING & VALIDATION
# =============================================================
# load_data.py — Load raw dataset and run basic validation checks

import pandas as pd
from pathlib import Path
from config import RAW_DATA_PATH

# ── Expected columns ─────────────────────────────────────────
EXPECTED_COLUMNS = [
    "job_title", "experience_level", "employment_type", "work_models",
    "work_year", "employee_residence", "salary", "salary_currency",
    "salary_in_usd", "company_location", "company_size"
]

def load_raw_data() -> pd.DataFrame:
    """
    Load raw CSV from path defined in config.py.
    Validates file existence and expected column structure.
    Returns a DataFrame ready for cleaning.
    """
    # Verify file exists before loading
    if not Path(RAW_DATA_PATH).exists():
        raise FileNotFoundError(f"Dataset not found at: {RAW_DATA_PATH}")

    df = pd.read_csv(RAW_DATA_PATH)

    # ── Column validation ─────────────────────────────────────
    missing_cols = [col for col in EXPECTED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing expected columns: {missing_cols}")

    # ── Basic report ──────────────────────────────────────────
    print("=" * 50)
    print("DATA LOADING — VALIDATION REPORT")
    print("=" * 50)
    print(f"Shape        : {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"Null values  : {df.isnull().sum().sum()}")
    print(f"Duplicates   : {df.duplicated().sum()}")
    print(f"Years covered: {sorted(df['work_year'].unique())}")
    print("=" * 50)

    return df


if __name__ == "__main__":
    df = load_raw_data()