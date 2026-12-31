# Architecture

## Implemented guided lab (observed)

### Batch path

```mermaid
flowchart LR
    C[(Customers)] --> J[AWS Glue ETL / Spark SQL]
    P[(Products)] --> J
    R[(Ratings)] --> J
    J --> S[(S3 Snappy Parquet)]
    J --> D[Glue Data Catalog]
    T[Terraform modules] -. provision configuration .-> J
```

The pre-existing RDS MySQL source was read using a Glue JDBC connection. Three tables were joined on customer and product keys; 13 columns were selected. Glue wrote Snappy-compressed Parquet under `ratings_ml_training/customerNumber=...` and updated catalog metadata. The observed output is 98 objects across 98 partitions. A crawler was created with a different (gold) prefix, while the sink updated the catalog directly.

### Artifact path

```mermaid
flowchart LR
    S[S3 supplied ML artifacts] --> A[aws_s3 import]
    A --> I[(item_emb: 109)]
    A --> U[(user_emb: 98)]
    I --> Q[Standalone pgvector similarity query]
```

The model and its scalers were supplied by the course; the batch dataset was not used to train a model during the lab. The vector database was RDS PostgreSQL 17.7 with pgvector and native S3 import. Both tables have 32-dimensional vectors and primary keys; the supplied DDL did not create a specialized vector search index.

### Streaming path

```mermaid
sequenceDiagram
    participant P as Simulated producer
    participant K as Kinesis
    participant F as Firehose
    participant T as Transform Lambda
    participant I as Inference Function URL
    participant S as S3
    P->>K: Activity event
    K->>F: Stream records
    F->>T: Buffered batch
    T->>I: HTTP feature/inference requests
    I-->>T: HTTP 403 (observed)
    T-->>F: Error payload incorrectly marked Ok
    F->>S: Buffered object delivery
```

Kinesis reported four open shards; Firehose was active with Kinesis as source, 300-second destination buffer, 5 MiB buffer size and no compression. Transformation Lambda used Python 3.12, ARM64, 128 MB and a 60-second timeout. Inference was configured to access the vector database, but HTTP authorization failed before its functionality could be verified. The application used an unauthenticated HTTP Function URL. See [incident analysis](inference-incident.md).

## Proposed production architecture (not deployed)

```mermaid
flowchart TD
    A[Shopping application] -->|request| B[Authenticated serving API]
    B --> M[Inference service]
    M <--> V[(Private vector database)]
    M -->|recommendation response| B
    B -->|result| A
    M -->|asynchronous outcome event| Q[Kinesis output stream]
    Q --> F[Firehose]
    F --> S[(S3 recommendation history)]
    M -. metrics and traces .-> O[Monitoring and alarms]
    E[Source DB] --> G[Scheduled Glue ETL]
    G --> D[(Versioned training dataset)]
    D -. external ML training .-> R[Versioned model registry/artifacts]
    R --> M
    R --> V
```

Keep buffered historical storage outside the synchronous response path. Choose API and inference compute after profiling; use authenticated service-to-service invocation, versioned artifacts, private database access, failure handling and output validation. A low-latency service must be measured under realistic load; no service selection guarantees one second.

## References

- [AWS Glue](https://aws.amazon.com/glue/)
- [Firehose transformation](https://docs.aws.amazon.com/firehose/latest/dev/data-transformation.html)
- [Firehose delivery](https://docs.aws.amazon.com/firehose/latest/dev/basic-deliver.html)
- [Lambda Function URL authorization](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html)
- [pgvector](https://github.com/pgvector/pgvector)
