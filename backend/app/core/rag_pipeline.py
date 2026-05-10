from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from app.core.embeddings import create_embedding
from app.core.vector_search import search_similar_chunks
from app.core.prompts import QA_PROMPT

llm = ChatOpenAI(
    temperature=0,
    model="gpt-4o-mini"
)



def answer_question(
    db,
    repo_id,
    question
):

    query_embedding = create_embedding(question)

    chunks = search_similar_chunks(
        db,
        query_embedding,
        repo_id
    )

    context = "\n\n".join([
        chunk.chunk_text
        for chunk in chunks
    ])

    prompt = PromptTemplate(
        input_variables=[
            "context",
            "question"
        ],
        template=QA_PROMPT
    )

    final_prompt = prompt.format(
        context=context,
        question=question
    )

    response = llm.invoke(final_prompt)

    return response.content