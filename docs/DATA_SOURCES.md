# DATA SOURCES

## Purpose

This document defines all external data sources used within the World Cup Forecasting MLOps Platform.

The objective is to ensure reproducibility, transparency and maintainability of the data ingestion layer.

---

# Source 1: International Football Results Dataset

## Description

Historical international football match results dataset containing matches from 1872 onwards.

## Source Type

Static CSV Dataset

## Repository

https://github.com/martj42/international_results

## Usage

Primary training dataset.

Provides:

* Match dates
* Teams
* Scores
* Tournament information
* Venue information

## Key Fields

| Field      | Description               |
| ---------- | ------------------------- |
| date       | Match date                |
| home_team  | Home team                 |
| away_team  | Away team                 |
| home_score | Goals scored by home team |
| away_score | Goals scored by away team |
| tournament | Competition name          |
| city       | Match city                |
| country    | Match country             |
| neutral    | Neutral venue flag        |

## Refresh Strategy

Dataset pulled during ingestion pipeline execution.

---

# Source 2: World Football Elo Ratings

## Description

Historical Elo ratings for international football teams.

## Source Type

Rating Dataset

## Website

https://eloratings.net

## Usage

Provides team strength indicators.

Used to generate:

* Home Elo
* Away Elo
* Elo Difference
* Elo Trend Features

## Key Fields

| Field      | Description |
| ---------- | ----------- |
| team       | Team name   |
| date       | Rating date |
| elo_rating | Elo score   |
| rank       | Elo ranking |

## Refresh Strategy

Periodic ingestion during pipeline execution.

---

# Future Sources

The following may be incorporated in future releases:

* FIFA Rankings
* Transfermarkt squad valuations
* Player availability datasets
* Injury data
* Expected Goals (xG) datasets

These are not required for MVP delivery.

---

# Data Governance

All data sources must satisfy:

* Public accessibility
* Non-commercial usage allowance
* Reproducibility requirements
* Automated ingestion capability

No manually maintained datasets should be used.
