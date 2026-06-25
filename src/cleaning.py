# =============================================================
# SECTION 3 — DATA CLEANING & CPI ADJUSTMENT
# =============================================================
# cleaning.py — Apply CPI deflators to enable cross-year salary comparison

import pandas as pd
from config import CPI_DEFLATORS, PROCESSED_DATA_PATH


def apply_cpi_deflators(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert nominal salaries to real 2024 USD using CPI deflators.
    
    Methodology: cross-section dataset — observations are independent
    individuals per year, not the same person tracked over time.
    CPI deflators source: US Bureau of Labor Statistics.
    Base year: 2024 (deflator = 1.000)
    
    Returns DataFrame with new column: salary_real_2024
    """
    # Map each work_year to its CPI deflator
    df["cpi_deflator"] = df["work_year"].map(CPI_DEFLATORS)

    # Apply deflator: real salary = nominal salary × deflator
    df["salary_real_2024"] = (df["salary_in_usd"] * df["cpi_deflator"]).round(0)

    return df


def run_cleaning_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    """
    Master cleaning function — runs all cleaning steps in order.
    Add new cleaning steps here as the project grows.
    """
    print("Starting cleaning pipeline...")

    df = apply_cpi_deflators(df)

    print(f"  ✓ CPI deflators applied — salary_real_2024 created")
    print(f"  ✓ Salary range (real 2024 USD): "
          f"${df['salary_real_2024'].min():,.0f} — ${df['salary_real_2024'].max():,.0f}")

    return df


def save_processed_data(df: pd.DataFrame) -> None:
    """Save cleaned DataFrame to processed data path defined in config.py"""
    df.to_csv(PROCESSED_DATA_PATH, index=False)
    print(f"  ✓ Processed data saved to: {PROCESSED_DATA_PATH}")


if __name__ == "__main__":
    from load_data import load_raw_data

    df = load_raw_data()
    df = run_cleaning_pipeline(df)
    save_processed_data(df)