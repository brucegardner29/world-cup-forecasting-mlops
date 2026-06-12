# PROJECT MASTER PLAN

## World Cup Forecasting MLOps Platform

### Project Overview

This project aims to build a production-style Machine Learning Operations (MLOps) platform that predicts FIFA World Cup 2026 football match outcomes.

The objective is not only to create a predictive model, but also to demonstrate the full machine learning lifecycle used in industry, including data ingestion, validation, feature engineering, experiment tracking, model deployment, API serving, dashboard visualisation, testing, containerisation and CI/CD.

The project is designed primarily as a portfolio piece for Machine Learning Engineer graduate roles.

---

# Project Objectives

## Primary Objective

Build an end-to-end MLOps platform capable of:

* Collecting football match data automatically
* Validating incoming datasets
* Engineering predictive features
* Training machine learning models
* Tracking experiments
* Registering production models
* Serving predictions via API
* Displaying predictions in a dashboard
* Simulating FIFA World Cup 2026 outcomes

## Secondary Objectives

Demonstrate competency in:

* Python
* SQL
* Docker
* Git
* CI/CD
* MLOps workflows
* API development
* Data engineering fundamentals
* Model deployment

---

# Project Scope

## Included

### Data Engineering

* Historical football match collection
* Automated data ingestion
* Data validation
* Feature generation
* Database storage

### Machine Learning

* Classification modelling
* Probability estimation
* Hyperparameter tuning
* Model evaluation
* Experiment tracking

### MLOps

* MLflow
* Docker
* GitHub Actions
* Model Registry
* Automated pipelines

### Serving Layer

* FastAPI
* Prediction endpoints

### Visualisation

* Streamlit dashboard
* Match prediction interface
* Tournament simulation interface

---

## Excluded

The following are intentionally out of scope:

* Sports betting systems
* Real-time in-game prediction
* Computer vision
* LLM applications
* Deep learning architectures
* Streaming infrastructure
* Cloud infrastructure certifications

---

# Prediction Problem Definition

## Input

Two international football teams and associated historical statistics.

Example:

England vs Germany

## Output

Predicted probabilities:

* Home Win
* Draw
* Away Win

Example:

Home Win: 42%
Draw: 27%
Away Win: 31%

---

# Success Criteria

## Engineering Success

* Automated ingestion pipeline operational
* Data validation checks implemented
* Reproducible training pipeline
* Docker deployment functional
* API deployment functional
* Dashboard deployment functional
* CI/CD pipeline operational

## Machine Learning Success

* Performance exceeds baseline model
* Model evaluation fully documented
* Experiment tracking implemented
* Model registry implemented

## Portfolio Success

Project demonstrates end-to-end ML Engineering capabilities suitable for graduate recruitment processes.

---

# Technology Stack

## Languages

* Python
* SQL

## Machine Learning

* Scikit-Learn
* XGBoost
* LightGBM

## Data Processing

* Pandas
* NumPy

## Validation

* Great Expectations

## Experiment Tracking

* MLflow

## Database

* PostgreSQL

## API

* FastAPI

## Dashboard

* Streamlit

## Containerisation

* Docker

## Version Control

* Git
* GitHub

## CI/CD

* GitHub Actions

---

# High-Level Architecture

Football Data Sources
↓
Data Ingestion
↓
Raw Data Storage
↓
Data Validation
↓
Feature Engineering
↓
Model Training
↓
MLflow Tracking
↓
Model Registry
↓
FastAPI Serving Layer
↓
Streamlit Dashboard

---

# Development Roadmap

## Phase 0

Project Planning and Architecture

Deliverables:

* Project specification
* Architecture design
* Repository structure
* Technology decisions

Status:
Completed

---

## Phase 1

Data Source Discovery and Dataset Design

Deliverables:

* Data source selection
* Database schema
* Data dictionary
* Ingestion specification

Estimated Duration:
3–5 days

Status:
Pending

---

## Phase 2

Data Ingestion Layer

Deliverables:

* API connectors
* Data download scripts
* Raw data storage
* Logging

Estimated Duration:
1 week

Status:
Pending

---

## Phase 3

Data Validation Layer

Deliverables:

* Validation rules
* Schema checks
* Data quality reports

Estimated Duration:
3–4 days

Status:
Pending

---

## Phase 4

Feature Engineering

Deliverables:

* Team strength features
* Form features
* Historical matchup features
* Feature store outputs

Estimated Duration:
1 week

Status:
Pending

---

## Phase 5

Baseline Modelling

Deliverables:

* Baseline classifier
* Evaluation pipeline
* Initial metrics

Estimated Duration:
3–4 days

Status:
Pending

---

## Phase 6

Advanced Modelling

Deliverables:

* XGBoost model
* Hyperparameter tuning
* Cross-validation strategy

Estimated Duration:
1 week

Status:
Pending

---

## Phase 7

Experiment Tracking and Registry

Deliverables:

* MLflow integration
* Model comparison
* Registry workflow

Estimated Duration:
3–4 days

Status:
Pending

---

## Phase 8

API Development

Deliverables:

* FastAPI application
* Prediction endpoints
* Input validation

Estimated Duration:
1 week

Status:
Pending

---

## Phase 9

Dashboard Development

Deliverables:

* Streamlit dashboard
* Match prediction interface
* Tournament simulation interface

Estimated Duration:
1 week

Status:
Pending

---

## Phase 10

Containerisation

Deliverables:

* Dockerfiles
* Docker Compose
* Local deployment

Estimated Duration:
3–4 days

Status:
Pending

---

## Phase 11

CI/CD Implementation

Deliverables:

* Automated testing
* Linting
* Build verification

Estimated Duration:
3–4 days

Status:
Pending

---

## Phase 12

Monitoring and Enhancement

Deliverables:

* Prediction monitoring
* Drift detection planning
* Project refinements

Estimated Duration:
1 week

Status:
Pending

---

# Repository Structure

world-cup-forecasting-mlops/

├── data/

├── src/

├── tests/

├── notebooks/

├── docs/

├── configs/

├── docker/

├── mlruns/

├── README.md

├── PROJECT_MASTER_PLAN.md

├── requirements.txt

└── docker-compose.yml

---

# Final Deliverable

A fully reproducible, containerised MLOps platform capable of predicting FIFA World Cup 2026 football match outcomes while demonstrating industry-standard Machine Learning Engineering practices.
