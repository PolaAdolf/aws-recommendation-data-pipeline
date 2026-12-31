# LinkedIn post draft

**Publication note:** Make the repository public only after reviewing its contents. The draft below describes verified results accurately and does not claim successful production recommendation serving.

A pipeline can be healthy in the AWS console and still deliver the wrong data.

I recently completed a guided AWS Data Engineering lab (100% assessment score), building batch and streaming data infrastructure for an e-commerce recommendation system — from stakeholder requirements to deployment and validation.

🏗️ **Architecture**
- Batch: RDS MySQL → AWS Glue (Spark SQL) → S3 Parquet
- Vector storage: PostgreSQL + pgvector, using supplied ML embeddings
- Streaming: Kinesis Data Streams → Data Firehose → Lambda → S3
- Infrastructure as Code: Terraform

📊 **What I verified**
- 2,532 source ratings across 98 rated customers and 109 products
- 18 infrastructure resources provisioned
- Glue ETL completed in 112 seconds
- 98 partitioned Parquet files
- 207 embeddings, each with 32 dimensions and no null vectors
- Streaming records delivered to S3

🔎 **The most valuable lesson:** I inspected the delivered payloads instead of trusting service status. All 14 records in one sampled file contained inference authorization errors. Root-cause analysis showed that the provided Lambda Function URL policy lacked a required permission; the course IAM role prevented the fix.

The assessment passed, but successful end-to-end inference was not verified.

This reinforced something important as I move deeper into data engineering: production readiness is not just infrastructure deployment. It requires data contracts, security, semantic validation, observability, and recovery.

I've documented the architecture, actual results, incident analysis and proposed production improvements in my portfolio:

https://github.com/PolaAdolf/aws-recommendation-data-pipeline

#DataEngineering #AWS #Terraform #DataArchitecture #PostgreSQL #StreamingData
