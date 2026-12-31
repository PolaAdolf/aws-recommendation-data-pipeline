# Architecture decision records

These decisions describe the guided architecture and independent analysis. Alternatives were evaluated conceptually, not benchmarked.

| ADR | Decision | Rationale | Trade-off / reconsider when |
|---|---|---|---|
| 001 | Separate training batch from streaming inference | Different work patterns and latency needs | More interfaces; shared feature definitions are needed |
| 002 | Glue ETL rather than custom EC2 or Lambda ETL | Managed Spark and metadata integration reduce operations | EMR if framework control is needed; Lambda for bounded lightweight jobs |
| 003 | S3 Parquet + Snappy for training delivery | File-oriented ML consumer; columnar storage | Partition design and file compaction matter at scale |
| 004 | Kinesis rather than MSK for lab ingestion | AWS-native managed streaming; no Kafka dependency | MSK when Kafka ecosystem or portability are key |
| 005 | Firehose for asynchronous delivery | Managed buffering and destination integration | Not the critical path for sub-second interactive serving |
| 006 | PostgreSQL + pgvector | Relational IDs and vector retrieval in one store | Benchmark exact vs indexed retrieval, memory and recall |
| 007 | Precomputed course vectors and model artifacts | Separate data engineering from model training | Version compatibility and coordinated rollout required |
| 008 | Terraform modules | Repeatable configuration and change previews | Protect remote state and enforce plan review in production |
| 009 | Validate payload semantics, not only infrastructure | Observed HTTP errors persisted as successful records | Define a strict output contract and quarantine/replay path |
| 010 | Authenticated inference in production (proposed) | Avoid exposing user-feature processing via public URLs | Use scoped roles and appropriately signed or SDK invocation |

The lab uses customer-level partitioning. It produced one small object per observed customer; a production partition scheme should be selected from access patterns and data volume, not copied blindly.
