# Production roadmap (proposed, not implemented)

| Priority | Improvement | Acceptance criterion |
|---|---|---|
| P0 | Fix inference authorization with authenticated invocation | Only designated caller can invoke; expected response validated |
| P0 | Validate HTTP status and output schema | Errors are not marked as successful data; failures observable and replayable |
| P0 | Private PostgreSQL and restricted security groups | No public database ingress; application access only |
| P0 | Secrets Manager and least-privilege IAM | No committed secrets or broad wildcard resource access |
| P1 | Decouple interactive inference from buffered history | Direct application response; archival failures do not prevent serving |
| P1 | Define latency SLO and traffic model | Measure p50/p95/p99, error rate and throughput under representative load |
| P1 | Idempotent ETL, schema contracts and reconciliation | Re-running a batch does not duplicate rows; validated counts and types |
| P1 | Model and embedding lifecycle | Compatible versions deployed atomically; rollback and provenance |
| P1 | Observability, DLQ/quarantine and recovery | Alerts verified; recovery exercise meets agreed RPO/RTO |
| P2 | Optimize vector retrieval | Benchmark exact versus HNSW or IVFFlat using latency and recall |
| P2 | Data lake small-file optimization | Target layout validated against query patterns and costs |
| P2 | IaC CI/CD, protected remote state | Reviewed plans, version pinning, drift checks and secret scanning |

The lab's public database, unrestricted PostgreSQL ingress, broad IAM policies, and master credentials should not be carried into production. Storage encryption was not established from the available outputs; verify it rather than assume its status. No production-ready claim is made.
