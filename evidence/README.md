# Sanitized evidence register

This register summarizes learner-provided lab outputs dated 31 December 2026 rather than copying terminal transcripts. No raw account IDs, endpoint hostnames, session identifiers, credential-derived Terraform values, customer contact details or credentials are included.

| Evidence | Observed |
|---|---|
| MySQL table list, schema and SQL checks | 9 tables; 2,532 ratings; 98 customers; 109 products; 0 invalid ratings or missing references |
| Terraform apply summaries | Three applies each added 6 resources, no changes or destruction |
| Glue CLI status | SUCCEEDED; execution time 112 seconds |
| S3 data lake listing | 98 objects, 98 customer prefixes, 282,735 bytes |
| Catalog inspection | Rating stored as string; 12 columns excluding partition key |
| PostgreSQL terminal | TLS 1.3; pgvector 0.8.0, aws_s3 1.2 |
| PostgreSQL import and dimensions | 109 item, 98 user vectors; each 32 dimensions; 0 null vectors |
| Standalone similarity query | 5 results, highest score 0.843636 |
| Lambda configuration | Active / Successful; expected variables present |
| Kinesis and Firehose CLI | Active, 4 shards, Kinesis stream source |
| CloudWatch screenshot | Transformation processing logs |
| S3 recommendation listing | 4 objects; 36,462 bytes at inspected snapshot |
| Decoded latest object | 14 records with both recommendation and similarity HTTP 403 errors |
| IAM read-only policy check and denied writes | Missing InvokeFunction; modification blocked by role permissions |
| Course grading screenshot | 100% |

This is a provenance summary, not a raw execution log. Original screenshots remain private pending manual redaction and a licensing review. See the detailed [test report](../docs/validation-results.md).
