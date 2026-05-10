from app.core.rag_pipeline import answer_question



def ask_question(
    db,
    repo_id,
    question
):

    answer = answer_question(
        db,
        repo_id,
        question
    )

    return answer