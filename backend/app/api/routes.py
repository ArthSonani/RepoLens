from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.schemas import RepoRequest, QuestionRequest
from app.services.repo_service import analyze_repository
from app.services.qa_service import ask_question

router = APIRouter()


@router.post("/analyze-repo")
def analyze_repo(
    request: RepoRequest,
    db: Session = Depends(get_db)
):

    repo_id = analyze_repository(
        db,
        request.repo_url
    )

    return {
        "message": "Repository analyzed successfully",
        "repo_id": repo_id
    }


@router.post("/ask-question")
def ask_repo_question(
    request: QuestionRequest,
    db: Session = Depends(get_db)
):

    answer = ask_question(
        db,
        request.repo_id,
        request.question
    )

    return {
        "answer": answer
    }