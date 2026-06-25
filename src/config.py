# =============================================================
# SECTION 1 — PROJECT CONFIGURATION
# =============================================================
# config.py — Global constants and paths for ds-salary-analysis
# All other scripts import from here. Never hardcode paths elsewhere.

from pathlib import Path

# ── Project root ─────────────────────────────────────────────
ROOT_DIR = Path(__file__).resolve().parent.parent

# ── Data paths ───────────────────────────────────────────────
RAW_DATA_PATH       = ROOT_DIR / "data" / "raw"  / "ds_salaries.csv"
PROCESSED_DATA_PATH = ROOT_DIR / "data" / "processed" / "ds_salaries_clean.csv"

# ── Output path ──────────────────────────────────────────────
OUTPUT_PATH = ROOT_DIR / "outputs"

# ── CPI deflators (base year: 2024) ──────────────────────────
# Source: US Bureau of Labor Statistics
# Purpose: convert nominal salaries to real 2024 USD
CPI_DEFLATORS = {
    2020: 1.210,
    2021: 1.155,
    2022: 1.068,
    2023: 1.029,
    2024: 1.000,
}

# ── Reproducibility ──────────────────────────────────────────
RANDOM_STATE = 42