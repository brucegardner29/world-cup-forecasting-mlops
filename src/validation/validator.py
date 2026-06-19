import pandas as pd 
from .schema import MATCH_SCHEMA, REQUIRED_COLUMNS
from .rules import (
    check_required_columns, 
    check_missing_values, 
    check_duplicates, 
    check_score_logic
)
from src.utils.logger import setup_logger

logger = setup_logger("validating")

class MatchDataValidator:

    def __init__(self):
        pass

    def validate(self, df: pd.DataFrame) -> pd.DataFrame:
        logger.info("[VALIDATION] Starting validation...")

        check_required_columns(df, REQUIRED_COLUMNS)

        df = self._enforce_types(df)

        check_missing_values(df)
        check_duplicates(df)
        check_score_logic(df)

        logger.info("[VALIDATION] Data is valid.")

        missing_scores = df[
        df["home_score"].isna() |
        df["away_score"].isna()
]

        print(missing_scores.head())
        print(missing_scores["date"].tail())

        return df 
    
    def _enforce_types(self, df: pd.DataFrame) -> pd.DataFrame:
        for col, dtype in MATCH_SCHEMA.items():
            df[col] = df[col].astype(dtype)
        return df

