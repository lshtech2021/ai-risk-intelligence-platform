# Acceptance Matrix

## Performance Benchmarks

| Requirement | Validation Method | Evidence |
|---|---|---|
| >= 50,000 events/sec ingestion | Kafka producer/consumer load test (sustained 30 min) | Load test report + broker metrics |
| <= 2s ingestion latency | Event timestamp delta from source to validated topic | p95 latency dashboard export |
| <= 50ms feature retrieval | API synthetic benchmark against online feature store | p95 latency report |
| >= 90% precision | Holdout + production shadow validation | Evaluation notebook + signed metrics |
| <= 80ms scoring latency | Inference endpoint benchmark | p95/p99 latency trace |
| <= 400ms API response | k6/Gatling API suite | SLO report |
| <= 1.5s dashboard load | Lighthouse/Web Vitals on production URLs | Performance audit export |

## Operational Completion

- Production cluster deployed and accessible.
- CI/CD pipelines with gated tests and rollback policy active.
- Prometheus and Grafana dashboards active.
- Source code, model artifacts, documentation, and access credentials transferred.
