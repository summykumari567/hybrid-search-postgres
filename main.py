import psycopg2
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# -----------------------------
# Generate Embedding
# -----------------------------
def embed(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


# -----------------------------
# Hybrid Search (RRF)
# -----------------------------
def hybrid_search(conn, query: str, alpha=0.5, k=10):
    emb = embed(query)

    with conn.cursor() as cur:
        cur.execute("""
        WITH semantic AS (
            SELECT id, 1.0/(ROW_NUMBER() OVER (ORDER BY embedding <=> %s)) AS rrf_sem
            FROM documents
            ORDER BY embedding <=> %s
            LIMIT 60
        ),
        lexical AS (
            SELECT id, 1.0/(ROW_NUMBER() OVER (ORDER BY ts_rank DESC)) AS rrf_lex
            FROM documents, plainto_tsquery('english', %s) query
            WHERE tsv @@ query
            ORDER BY ts_rank DESC
            LIMIT 60
        )
        SELECT COALESCE(s.id, l.id) AS id,
        (%s * COALESCE(rrf_sem,0) + (1-%s) * COALESCE(rrf_lex,0)) AS score
        FROM semantic s
        FULL OUTER JOIN lexical l USING(id)
        ORDER BY score DESC
        LIMIT %s;
        """, (emb, emb, query, alpha, alpha, k))

        return cur.fetchall()


# -----------------------------
# Run Example
# -----------------------------
if __name__ == "__main__":
    conn = psycopg2.connect(
        dbname="testdb",
        user="postgres",
        password="password",
        host="localhost",
        port="5432"
    )

    results = hybrid_search(conn, "AI applications", alpha=0.6)

    for r in results:
        print(r)

    conn.close()