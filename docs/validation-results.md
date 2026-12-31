# Validation results

**Run date:** 31 December 2026. Temporary course AWS environment. Results derive from terminal output and course console screenshots supplied by the learner. No live production load or model-quality evaluation was performed.

| Test | Observed result | Outcome |
|---|---|---|
| MySQL connection and schema | 9 tables; MySQL 8.4.8 | Pass |
| Source counts | 2,532 ratings; 98 rated customers; 109 rated products | Pass |
| Valid rating labels | 0 outside 1–5 | Pass |
| Referential integrity | 0 missing customer and 0 missing product references | Pass |
| ETL deploy | 6 resources added; 0 changed/deleted | Pass |
| Glue job | SUCCEEDED; 112 seconds | Pass |
| S3 training file availability | 98 objects; 282,735 bytes; 98 partitions | Pass |
| Glue catalog | 12 non-partition columns; rating remains string | Pass with finding |
| Output row count | Not reconciled | Not tested |
| Vector infrastructure | 6 resources added; PostgreSQL 17.7; 5m15s DB creation | Pass |
| Vector import | 109 items + 98 users; 32 dims; 0 null vectors | Pass |
| Standalone cosine search | 5 rows; highest returned similarity 0.843636 | Pass |
| Inference environment configuration | Active; Successful; expected variable names present | Pass (configuration only) |
| Streaming deployment | 6 resources added; 0 changed/deleted | Pass |
| Kinesis / Firehose | Active; 4 shards; Kinesis stream source | Pass |
| Transformation function | Execution logs visible in console | Pass (invocation only) |
| S3 streaming snapshot | 4 objects; 36,462 bytes | Pass (delivery only) |
| Sample payload validation | 14 decoded records; 14 recommendation errors and 14 similarity errors | Fail |
| IAM remediation | CLI and console denied policy writes | Blocked |
| Course grading | 100% | Pass |
| 1-second latency / 10k concurrency | No benchmark | Not tested |
| Recommendation quality | No successful integrated inference verified | Not tested |

## Rating distribution

| Rating | Number |
|---:|---:|
| 1 | 224 |
| 2 | 562 |
| 3 | 859 |
| 4 | 632 |
| 5 | 255 |
| Total | 2,532 |

## Interpretation

The S3 partition count matches distinct rated customers, but does not prove the output row count. The average object size in the training snapshot is about 2.8 KiB (282,735 / 98 / 1024). This is a small educational dataset, not a scale benchmark. The standalone vector search proves retrieval ability, not the quality or correctness of model recommendations.

The sampled inference failure rate was 100% (14/14 records in one selected output object); it is not a measured rate for all traffic. Lambda invocation success and Firehose delivery success did not establish application-level success.
