# DATA DICTIONARY

## Purpose

Defines all fields used within the project.

---

# Raw Match Fields

## match_id

Unique identifier for a football match.

Type:
INTEGER

---

## date

Date match was played.

Type:
DATE

Example:
2022-11-21

---

## home_team

Home team name.

Type:
VARCHAR

Example:
England

---

## away_team

Away team name.

Type:
VARCHAR

Example:
Germany

---

## home_score

Goals scored by home team.

Type:
INTEGER

Example:
2

---

## away_score

Goals scored by away team.

Type:
INTEGER

Example:
1

---

## tournament

Competition name.

Type:
VARCHAR

Example:
FIFA World Cup

---

## neutral

Indicates whether match was played at a neutral venue.

Type:
BOOLEAN

Example:
True

---

# Engineered Features

## home_elo

Home team Elo rating before the match.

Type:
FLOAT

---

## away_elo

Away team Elo rating before the match.

Type:
FLOAT

---

## elo_difference

Calculated as:

home_elo - away_elo

Type:
FLOAT

---

## home_wins_last_5

Number of wins achieved by home team in previous five matches.

Type:
INTEGER

Range:
0–5

---

## away_wins_last_5

Number of wins achieved by away team in previous five matches.

Type:
INTEGER

Range:
0–5

---

## home_goal_difference

Average goal difference over previous five matches.

Type:
FLOAT

---

## away_goal_difference

Average goal difference over previous five matches.

Type:
FLOAT

---

## h2h_home_wins

Historical wins by home team against away team.

Type:
INTEGER

---

## h2h_away_wins

Historical wins by away team against home team.

Type:
INTEGER

---

## h2h_draws

Historical draws between both teams.

Type:
INTEGER

---

# Target Variable

## match_result

Classification target.

Encoding:

0 = Away Win

1 = Draw

2 = Home Win

Type:
INTEGER
