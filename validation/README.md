# Validation tooling

Original checks created for this portfolio repository, not copied from the lab. SQL is read-only and targets the lab's schema; it requires an authorized connection to the corresponding database. No credentials are stored here.

- `source_checks.sql`: MySQL counts, rating validity, foreign-key consistency and distribution.
- `vector_checks.sql`: PostgreSQL/pgvector counts, dimensions, nulls and exact cosine retrieval.
- `check_stream.py`: offline JSON-object stream validation, including concatenated objects from uncompressed Firehose output. It requires Python 3.10+ and emits only aggregate counts, not customer details.

Run from the repository root:

```bash
python -m unittest discover -s tests -v
python validation/check_stream.py tests/fixtures/valid.json
python validation/check_stream.py tests/fixtures/failed.json
```

The failure fixture must exit nonzero. A downloaded S3 object can be checked locally with the same script, but keep it out of source control.

The original lab's transformation code described a recommendation list of objects with item ID and score. Since usable inference payloads were never observed, the local tests use synthetic output and validate only that both recommendation fields contain nonempty lists of objects with nonempty string IDs and finite numeric scores. This intentionally conservative contract is a proposed acceptance gate; confirm the exact model contract and permitted empty-result semantics before using in production. It does not assess relevance, duplicate IDs, model version or catalog membership.
