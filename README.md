# AI Risk Intelligence Platform

Production-oriented implementation scaffold for a real-time AI risk intelligence system.

## Architecture

- `infra/docker-compose.yml`: local distributed stack (Kafka, Spark, Redis, Postgres, Prometheus, Grafana).
- `services/api`: FastAPI backend with JWT auth and risk inference API.
- `streaming/spark`: Spark Structured Streaming job for validation, feature generation, and sink to online features topic.
- `ml`: training and inference package for statistical + LSTM hybrid anomaly detection with ensemble scoring.
- `frontend`: React dashboard shell with real-time risk feed integration points.
- `docs/acceptance-matrix.md`: benchmark-to-test traceability and acceptance criteria.

## Quick Start

```bash
cd infra
cp .env.example .env
docker compose up -d
```

Backend:
```bash
cd services/api
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Spark job:
```bash
cd streaming/spark
pip install -r requirements.txt
python job.py
```

## Notes

This repository intentionally provides a production-focused baseline structure with real components and integration points; model quality and performance targets are achieved through environment sizing, data quality, and iterative tuning/validation.
