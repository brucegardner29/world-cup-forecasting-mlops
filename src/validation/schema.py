MATCH_SCHEMA = {
    "date": "datetime64[ns]",
    "home_team": "string",
    "away_team": "string",
    "home_score": "Int64",
    "away_score": "Int64",
    "tournament": "string",
    "city": "string",
    "country": "string"
}

REQUIRED_COLUMNS = list(MATCH_SCHEMA.keys())