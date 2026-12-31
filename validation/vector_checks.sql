-- PostgreSQL; requires pgvector and already-imported embedding tables.
SELECT 'items' AS entity, COUNT(*) AS records,
       COUNT(*) - COUNT(embedding) AS null_vectors,
       MIN(vector_dims(embedding)) AS min_dims,
       MAX(vector_dims(embedding)) AS max_dims
FROM item_emb
UNION ALL
SELECT 'users', COUNT(*), COUNT(*) - COUNT(embedding),
       MIN(vector_dims(embedding)), MAX(vector_dims(embedding))
FROM user_emb;

WITH reference AS (
    SELECT id, embedding FROM item_emb
    WHERE embedding IS NOT NULL AND vector_norm(embedding) > 0
    ORDER BY id LIMIT 1
)
SELECT r.id AS reference_id, i.id AS candidate_id,
       1 - (i.embedding <=> r.embedding) AS cosine_similarity
FROM item_emb AS i CROSS JOIN reference AS r
WHERE i.id <> r.id AND i.embedding IS NOT NULL
  AND vector_norm(i.embedding) > 0
ORDER BY i.embedding <=> r.embedding, i.id
LIMIT 5;
