# Deployment Guide

## Environments

- Local: Docker Compose with single-node Elasticsearch.
- Staging: managed PostgreSQL, managed Redis, and managed Elasticsearch/OpenSearch.
- Production: horizontally scaled API and frontend containers behind a load balancer.

## Configuration

Use environment variables for secrets and connection strings. Rotate `SECRET_KEY` through the deployment platform secret manager. Do not use demo credentials outside local development.

## CI/CD

GitHub Actions runs backend lint/tests and frontend typecheck/build on push and pull request. A production pipeline would add container image publishing, vulnerability scanning, and deployment promotion approvals.

