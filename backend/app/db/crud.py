from app.db.models import Repository, CodeChunk



def create_repository(
    db,
    repo_name,
    repo_url,
    owner
):

    repo = Repository(
        repo_name=repo_name,
        repo_url=repo_url,
        owner=owner
    )

    db.add(repo)

    db.commit()

    db.refresh(repo)

    return repo



def create_chunk(
    db,
    repository_id,
    file_path,
    chunk_text,
    embedding
):

    chunk = CodeChunk(
        repository_id=repository_id,
        file_path=file_path,
        chunk_text=chunk_text,
        embedding=embedding
    )

    db.add(chunk)

    db.commit()

    return chunk