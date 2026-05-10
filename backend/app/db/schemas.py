from pydantic import BaseModel


class RepoRequest(BaseModel):

    repo_url: str


class QuestionRequest(BaseModel):

    repo_id: int

    question: str