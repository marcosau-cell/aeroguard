# AEROGUARD - Aviation Predictive Maintenance System

[English](README.md) | [Português (Brasil)](README.pt-BR.md) | [日本語](README.ja.md) | [Español](README.es.md)

**An experimental research and software engineering project exploring data-driven aircraft engine health monitoring and predictive maintenance.**

**Status:** Early-stage research and planning - Independent portfolio project

## Overview

AEROGUARD is a personal engineering initiative focused on investigating how software engineering, data analysis, and machine learning can support aviation maintenance research.

The project aims to analyze historical and simulated aircraft engine sensor data, identify unusual behavior, study degradation patterns, and eventually estimate the remaining useful life (RUL) of components.

Rather than building only a visualization dashboard, I intend to develop an end-to-end research prototype with reproducible experiments, explainable results, automated tests, and clear technical documentation.

## Problem and motivation

Aircraft components experience wear and degradation over time. Analyzing sensor measurements may help researchers identify changes in component condition and investigate potential failures earlier.

However, predictive maintenance also introduces important challenges: measurement noise, changing operating conditions, false alarms, missed detections, and uncertainty in predictions.

AEROGUARD will explore how these challenges can be addressed through reliable data processing, transparent analytical methods, and traceable results.

## Research objectives

- Investigate aircraft engine degradation using public research datasets.
- Detect unusual sensor behavior and analyze degradation trends.
- Develop and evaluate models for remaining useful life estimation.
- Investigate false positives, false negatives, and prediction uncertainty.
- Present the evidence and limitations behind analytical results.
- Maintain reproducible experiments and a traceable history of analyses.

## Dataset

The initial research will use **NASA C-MAPSS (Commercial Modular Aero-Propulsion System Simulation)**, a publicly available dataset containing simulated turbofan engine degradation trajectories and sensor measurements.

The first experiments will focus on the **FD001** subset to establish a manageable and reproducible baseline before exploring more complex operating conditions.

The dataset represents simulated engine behavior, not live aircraft telemetry.

## Proposed technology stack

| Technology | Intended purpose |
| --- | --- |
| Angular | Frontend and interactive data visualization |
| NestJS | Backend, REST API, and application logic |
| TypeScript | Primary application development language |
| PostgreSQL | Relational storage of sensor data and analysis results |
| Python | Data processing, statistical analysis, and future machine learning |
| Docker | Reproducible development and deployment environments |
| GitHub Actions | Continuous integration and automated testing |
| Cloud infrastructure | Future public demonstration and deployment; provider to be determined |

The architecture will evolve according to research findings, application requirements, and available computing resources. Additional frameworks and dependencies will be introduced only when justified.

## First prototype - Engine Health Monitoring

The initial MVP will focus on understanding and validating data before introducing predictive models.

- Import and validate NASA C-MAPSS FD001 records.
- Store structured engine and sensor data in PostgreSQL.
- Retrieve individual engine histories through a REST API.
- Visualize sensor measurements and trends over operating cycles.
- Record analytical findings and document their limitations.

## Development roadmap

| Phase | Planned deliverables |
| --- | --- |
| 01 - Research and discovery | Aviation maintenance fundamentals, literature review, and dataset exploration |
| 02 - Data engineering | Data ingestion, validation, transformation, and relational modeling |
| 03 - Core application | REST API, frontend, engine monitoring, and sensor visualization |
| 04 - Predictive analytics | Statistical baselines, anomaly detection, and RUL estimation |
| 05 - Evaluation and explainability | Model evaluation, error analysis, uncertainty, and traceability |
| 06 - Professional release | Automated testing, CI/CD, deployment, and technical documentation |

## Evaluation methodology

Future experiments will compare simple baseline models with more advanced approaches. RUL estimates will be evaluated using metrics such as Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE). Alert performance will be evaluated using suitable classification metrics when a defensible event definition and reference labels are available.

Training, validation, and testing will be separated appropriately by engine to reduce data leakage. Results, assumptions, model versions, and experimental limitations will be documented. No performance claims are made at this stage.

## Project status

The project is currently in its research and discovery phase. The NASA dataset has been obtained, and initial study is focused on maintenance strategies, anomaly detection, degradation, and RUL concepts.

The MVP, application architecture, automated tests, predictive models, and public deployment are planned deliverables and have not yet been implemented or validated.

## About the developer

I am currently studying Full Stack Development through SENAI in partnership with Petrobras and have completed five semesters of Computer Science. AEROGUARD is an independent portfolio project through which I aim to deepen my knowledge of software architecture, relational databases, Python, data engineering, machine learning, and professional software development practices.

My goal is to build a technically grounded, well-documented application while actively developing the skills required to design, implement, test, and explain its components.

## Safety and scope

AEROGUARD is an experimental educational and research prototype. It is not an operational aviation maintenance tool, has no aviation certification, and is not intended to support real-world airworthiness or maintenance decisions. It does not replace qualified aviation professionals, approved maintenance procedures, or certified systems.

## Initial references

- [NASA - C-MAPSS Jet Engine Simulated Data](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data)
- [NASA - Prognostics Center of Excellence Data Set Repository](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/)
- Saxena et al. (2008), [Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation](https://doi.org/10.1109/PHM.2008.4711414).

---

*Long-term vision: build a reproducible research prototype that demonstrates how responsible data analysis and software engineering can contribute to the study of aviation maintenance and reliability.*