from sqlalchemy import text



def search_similar_chunks(
    db,
    query_embedding,
    repo_id,
    limit=5
):

    sql = text("""
    SELECT
        chunk_text,
        file_path
    FROM code_chunks
    WHERE repository_id = :repo_id
    ORDER BY embedding <-> :embedding
    LIMIT :limit
    """)

    results = db.execute(
        sql,
        {
            "repo_id": repo_id,
            "embedding": str(query_embedding),
            "limit": limit
        }
    )

    return results.fetchall()