from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from qa import answer

app = FastAPI(title="Institute 360 API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Question(BaseModel):
    question: str


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(body: Question):
    reply, sources = answer(body.question)
    return {"answer": reply, "sources": sources}