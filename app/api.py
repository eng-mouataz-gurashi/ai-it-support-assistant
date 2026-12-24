from fastapi import FastAPI
from pydantic import BaseModel

from app.assistant import answer_question


app = FastAPI(title="AI IT Support Assistant")


class Question(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(payload: Question):
    return answer_question(payload.question)