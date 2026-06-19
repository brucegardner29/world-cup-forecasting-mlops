import pandas as pd
from collections import defaultdict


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

    df = df.sort_values("date").reset_index(drop=True)

    df["home_form"] = 0.0
    df["away_form"] = 0.0

    team_history = defaultdict(list)

    for idx, row in df.iterrows():

        home_team = row["home_team"]
        away_team = row["away_team"]

        home_history = team_history[home_team]
        away_history = team_history[away_team]

        # Form BEFORE current match
        if home_history:
            df.at[idx, "home_form"] = (
                sum(home_history[-window:])
                / len(home_history[-window:])
            )

        if away_history:
            df.at[idx, "away_form"] = (
                sum(away_history[-window:])
                / len(away_history[-window:])
            )

        # Update histories AFTER feature creation
        home_score = row["home_score"]
        away_score = row["away_score"]

        if home_score > away_score:
            home_points = 3
            away_points = 0

        elif home_score < away_score:
            home_points = 0
            away_points = 3

        else:
            home_points = 1
            away_points = 1

        team_history[home_team].append(home_points)
        team_history[away_team].append(away_points)

    return df


def build_features(df: pd.DataFrame) -> pd.DataFrame:

    df = create_target(df)

    df = calculate_team_form(df)

    return df