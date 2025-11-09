# ACEest Fitness — CI/CD Implementation Report

## Overview
This report documents the implementation of a CI/CD pipeline for ACEest Fitness & Gym using Jenkins, Docker, SonarQube, and Kubernetes.

## Architecture
GitHub → Jenkins → DockerHub → Minikube (Kubernetes)

## Tools
- GitHub for version control
- Jenkins for CI automation
- Docker for containerization
- Pytest for automated testing
- SonarQube for code quality
- Kubernetes (Minikube) for deployment

## Key Features
- Blue-Green, Canary, and Rolling update deployments supported
- Automated testing integrated in Jenkins pipeline
- Dockerized Flask app
- SonarQube quality gate configured

## Outcomes
The setup achieves continuous integration and delivery, improving release speed, quality, and reliability.
