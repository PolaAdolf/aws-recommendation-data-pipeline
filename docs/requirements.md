# Requirements and acceptance criteria

## Stakeholders

| Stakeholder | Responsibility |
|---|---|
| Product marketing manager | Personalized recommendations during shopping |
| Data scientist | Feature contract, model design and monitoring |
| Platform engineer | Source data and activity event integration |
| Data engineer | Ingest, transform, serve and validate data |

## Functional requirements

| ID | Requirement | Status in course implementation |
|---|---|---|
| B1 | Extract customer, item and rating data from relational source | Verified |
| B2 | Join relevant features and deliver tabular training data | ETL and catalog verified; output row reconciliation not run |
| B3 | Support fresh batches and feature evolution | Batch job executed once; repeatability not established |
| V1 | Import supplied user and item embeddings | Verified, 207 vectors |
| V2 | Retrieve similar items | Standalone cosine search verified |
| S1 | Ingest simulated browsing and cart events | Verified by downstream records |
| S2 | Extract features and integrate pretrained inference | Configuration verified; runtime authorization blocked |
| S3 | Generate customer and similar-item recommendations | Blocked |
| S4 | Persist recommendation outcomes for analysis | Delivery verified; sampled payloads contain errors |
| S5 | Deliver results directly to sales platform | Outside lab implementation scope |

## Non-functional requirements

| ID | Stakeholder requirement / scenario | Verification and status |
|---|---|---|
| N1 | About 1 second for recommendation data round trip | Not tested; buffered lab delivery is not a serving SLA |
| N2 | Activity spikes up to 10,000 concurrent users | Not load tested |
| N3 | Existing business base around 100,000 customers, with growth | Business context; actual lab ratings cover 98 customers |
| N4 | Flexible retraining: potentially weekly, monthly or quarterly | Scheduling not verified |
| N5 | Low operational overhead and adaptable features | Managed services selected; production operations not tested |

Security/privacy policies, availability target, throughput in events/second, retention, budget and RPO/RTO were not specified. These must be negotiated before production.

## Feature contract

Observed training schema: customerNumber (partition key), city, state, postalCode, country, creditLimit, productCode, productLine, productScale, quantityInStock, buyPrice, MSRP and productRating. The source ratings table has a composite customer/product primary key; the implemented data grain is a rated customer-product pair, rather than a guaranteed individual purchase event. The supplied ETL does not explicitly convert rating strings to numeric values. The catalog contains 12 non-partition fields plus customerNumber as the storage partition key.

## Acceptance gates for production (proposed)

1. Reconcile input and output row counts at the agreed grain and enforce feature schema and allowed ratings.
2. Verify item/user ID correspondence, vector dimensions and model/embedding version compatibility.
3. Validate inference responses and product IDs, reject error payloads, and observe success/failure counts.
4. Load-test an agreed latency percentile under an agreed traffic model; concurrency alone does not establish requests per second.
5. Confirm secure access, recovery, alerts, and operations runbook before serving customers.
