import pandas as pd
import logging

logger = logging.getLogger("cleaning")


def clean_matches(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean match dataset.
    """

    logger.info("[CLEANING] Starting cleaning process")

    # Remove matches without scores
    before = len(df)

    df = df.dropna(
        subset=["home_score", "away_score"]
    )

    logger.info(
        f"Removed {before - len(df)} future/unplayed matches"
    )

    # Remove duplicates
    before = len(df)

    df = df.drop_duplicates()

    logger.info(
        f"Removed {before - len(df)} duplicate rows"
    )

    # Sort chronologically
    df = df.sort_values("date")

    logger.info(
        f"Cleaning complete. Final rows: {len(df)}"
    )

    return df