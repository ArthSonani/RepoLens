from app.core.github_loader import get_repo_files
from app.core.chunker import chunk_text
from app.core.embeddings import create_embedding
from app.db.crud import create_repository, create_chunk



def analyze_repository(db, repo_url: str):

    repo_data = get_repo_files(repo_url)

    repo = create_repository(
        db=db,
        repo_name=repo_data["repo"],
        repo_url=repo_url,
        owner=repo_data["owner"]
    )

    for doc in repo_data["documents"]:

        chunks = chunk_text(doc["content"])

        for chunk in chunks:

            embedding = create_embedding(chunk)

            create_chunk(
                db=db,
                repository_id=repo.id,
                file_path=doc["file_path"],
                chunk_text=chunk,
                embedding=embedding
            )

    return repo.id