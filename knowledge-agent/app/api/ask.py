from fastapi import APIRouter
from pydantic import BaseModel

from app.rag import ask_agent


router = APIRouter()


class QuestionRequest(BaseModel):

    user_id: str

    question: str


@router.post("/ask")
def ask(request: QuestionRequest):

    answer, citations = ask_agent(

        user_id=request.user_id,

        question=request.question

    )

    return {

        "question": request.question,

        "answer": answer,

        "sources": citations

    }