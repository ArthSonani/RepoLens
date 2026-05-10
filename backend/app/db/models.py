from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector

from app.db.database import Base


class Repository(Base):

    __tablename__ = "repositories"

    id = Column(Integer, primary_key=True, index=True)

    repo_name = Column(String)

    repo_url = Column(String)

    owner = Column(String)

    chunks = relationship(
        "CodeChunk",
        back_populates="repository"
    )


class CodeChunk(Base):

    __tablename__ = "code_chunks"

    id = Column(Integer, primary_key=True, index=True)

    repository_id = Column(
        Integer,
        ForeignKey("repositories.id")
    )

    file_path = Column(String)

    chunk_text = Column(Text)

    embedding = Column(Vector(384))

    repository = relationship(
        "Repository",
        back_populates="chunks"
    )