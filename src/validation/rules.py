from src.utils.logger import setup_logger

logger = setup_logger("validation")

def check_required_columns(df, required_columns):
    missing = [c for c in required_columns if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


# def check_missing_values(df):
#     missing = df.isnull().sum()
#     if missing.any():
#         raise ValueError(f"Missing values detected:\n{missing[missing > 0]}")
    
def check_missing_values(df):
    missing = df.isnull().sum()

    if missing.any():
        logger.info("\n[VALIDATION WARNING] Missing values detected:")
        logger.info(missing[missing > 0])


def check_duplicates(df):
    if df.duplicated().any():
        raise ValueError("Duplicate rows detected")


def check_score_logic(df):
    # Basic sanity rule: scores must be >= 0
    if (df["home_score"] < 0).any() or (df["away_score"] < 0).any():
        raise ValueError("Negative scores found (invalid data)")