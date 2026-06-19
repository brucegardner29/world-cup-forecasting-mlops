import pandas as pd


def create_target(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create match result target.
    """

    df = df.copy()

    df["result"] = 0

    df.loc[
        df["home_score"] > df["away_score"],
        "result"
    ] = 1

    df.loc[
        df["home_score"] < df["away_score"],
        "result"
    ] = -1

    return df


def calculate_team_form(
    df: pd.DataFrame,
    window: int = 5
) -> pd.DataFrame:

    df = df.copy()

    df["home_form"] = 0.0
    df["away_form"] = 0.0

    return df


def build_features(df: pd.DataFrame) -> pd.DataFrame:

    df = create_target(df)

    df = calculate_team_form(df)

    return df