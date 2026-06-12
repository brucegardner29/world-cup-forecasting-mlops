# DATABASE SCHEMA

## Purpose

This document defines the PostgreSQL schema used throughout the project.

---

# Table: matches

## Description

Stores raw historical football match records.

### Columns

| Column     | Type                |
| ---------- | ------------------- |
| match_id   | INTEGER PRIMARY KEY |
| date       | DATE                |
| home_team  | VARCHAR             |
| away_team  | VARCHAR             |
| home_score | INTEGER             |
| away_score | INTEGER             |
| tournament | VARCHAR             |
| city       | VARCHAR             |
| country    | VARCHAR             |
| neutral    | BOOLEAN             |

---

# Table: team_elo

## Description

Stores historical Elo ratings.

### Columns

| Column     | Type    |
| ---------- | ------- |
| team       | VARCHAR |
| date       | DATE    |
| elo_rating | FLOAT   |
| rank       | INTEGER |

---

# Table: features

## Description

Stores engineered features used for model training.

### Columns

| Column               | Type    |
| -------------------- | ------- |
| match_id             | INTEGER |
| home_elo             | FLOAT   |
| away_elo             | FLOAT   |
| elo_difference       | FLOAT   |
| home_wins_last_5     | INTEGER |
| away_wins_last_5     | INTEGER |
| home_goal_difference | FLOAT   |
| away_goal_difference | FLOAT   |
| h2h_home_wins        | INTEGER |
| h2h_away_wins        | INTEGER |
| h2h_draws            | INTEGER |

Additional feature columns may be added during feature engineering development.

---

# Table: predictions

## Description

Stores model predictions generated through the API.

### Columns

| Column               | Type      |
| -------------------- | --------- |
| prediction_id        | UUID      |
| match_id             | INTEGER   |
| prediction_timestamp | TIMESTAMP |
| home_win_probability | FLOAT     |
| draw_probability     | FLOAT     |
| away_win_probability | FLOAT     |

---

# Relationships

matches
↓
features
↓
predictions

team_elo
↓
features

---

# Design Principles

* Raw data remains immutable
* Engineered features are reproducible
* Predictions are auditable
* Historical records are preserved
