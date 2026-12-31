# AWS Recommendation Data Pipeline

**Batch ETL · Streaming ingestion · Vector search · Infrastructure as Code**

A hands-on data engineering case study by **Pola Adolf**, completed on **31 December 2026** as part of a guided AWS data engineering course assignment.

[Architecture](docs/architecture.md) | [Requirements](docs/requirements.md) | [Decisions](docs/architecture-decisions.md) | [Validation](docs/validation-results.md) | [Incident report](docs/inference-incident.md) | [Production roadmap](docs/production-roadmap.md)

## Executive summary

The scenario is an e-commerce platform that needs fresh training datasets and personalized product recommendations from customer activity. I translated stakeholder requirements into a batch and streaming design, provisioned the supplied Terraform modules, executed the ETL workflow, imported model embeddings, configured inference, and validated the actual outputs.

**Course assessment: 100%.** The lab infrastructure was deployed and data delivery was verified. However, recommendation inference returned HTTP 403 because the provided Lambda Function URL policy lacked a required invocation permission. The assigned IAM role prevented remediation. Consequently, this is a validated **data delivery and vector retrieval** case study, not a claim of successful end-to-end recommendation generation or production readiness.

## Architecture implemented in the lab

```mermaid
flowchart LR
    subgraph B["Batch: training data"]
        R[(RDS MySQL)] --> G[AWS Glue ETL]
        G --> S[(S3 training Parquet)]
        G -. metadata .-> C[Glue Data Catalog]
    end
    S -. training outside lab scope .-> M[S3 supplied ML artifacts]
    M -->|CSV embeddings| V[(RDS PostgreSQL / pgvector)]
    subgraph T["Streaming: recommendation processing"]
        E[Simulated activity] --> K[Kinesis Data Streams]
        K --> F[Data Firehose]
        F -->|buffered batch| L[Transformation Lambda]
        L -->|HTTP request| I[Model inference Lambda]
        I -->|HTTP 403 observed| L
        L -->|records incl. errors| F
        F --> O[(S3 recommendation history)]
    end
    M -->|model & scalers| I
    V <-->|intended vector lookup| I
    L -. logs .-> W[CloudWatch]
```

See the [architecture notes](docs/architecture.md) for the separate, proposed low-latency production serving path.

## Observed results

| Metric | Observed result |
|---|---:|
| Source ratings | 2,532 |
| Distinct rated customers / products | 98 / 109 |
| Invalid ratings / missing references | 0 / 0 |
| Terraform resources added | 18 |
| Glue ETL runtime | 112 seconds |
| Training objects / customer partitions | 98 / 98 |
| Training data size | 282,735 bytes |
| User / item vectors | 98 / 109 |
| Embedding dimensionality | 32 |
| Null embeddings | 0 |
| Kinesis open shards | 4 |
| S3 streaming delivery snapshot | 4 objects, 36,462 bytes |
| Latest inspected file | 14 records; 14 recommendation and 14 similarity errors |

The 100,000 customers, 10,000 concurrent users and approximately one-second pipeline target describe the **scenario requirements**, not lab throughput or measured capacity. The 112 seconds is a single Glue run. No output row reconciliation or model accuracy benchmark was performed.

## Technology stack

- Amazon RDS MySQL, AWS Glue 4.0 (Spark SQL / PySpark), S3, Glue Data Catalog
- Terraform; Amazon RDS PostgreSQL 17.7, pgvector 0.8.0, aws_s3 1.2
- Kinesis Data Streams, Amazon Data Firehose, AWS Lambda (Python 3.12 transformation), CloudWatch
- Course-supplied pretrained model and preprocessing artifacts

## Repository contents

| Location | Purpose |
|---|---|
| [docs/](docs/) | Requirements, architecture, decisions, measured results and limitations |
| [validation/](validation/) | Original, read-only SQL and local output validation |
| [tests/](tests/) | Synthetic tests for successful and failed recommendation records |
| [evidence/](evidence/) | Sanitized aggregate evidence and provenance |
| [publication/](publication/) | LinkedIn draft and carousel |

### Reproduce the local validation

Python 3.10+; no third-party dependencies and no AWS credentials required.

```bash
python -m unittest discover -s tests -v
python validation/check_stream.py tests/fixtures/valid.json
python validation/check_stream.py tests/fixtures/failed.json
```

The final command intentionally returns exit code 1. The validator accepts newline-delimited or concatenated JSON objects and rejects records with inference errors or missing recommendation lists. [Usage and limitations](validation/README.md).

## Attribution and scope

This repository documents my execution and analysis of a guided Week 4 course lab, **Building End-to-End Batch and Streaming Pipelines Based on Stakeholder Requirements**. The supplied model, course infrastructure and original course implementation were not authored by me. This repository contains independent documentation and validation tooling, not the course's proprietary code, model files, raw logs, credentials or Terraform state. It is not a one-click AWS deployment template.

The proposed production design has not been deployed or benchmarked.

Author: [Pola Adolf](https://github.com/PolaAdolf)
