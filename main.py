from fastapi import FastAPI
from schemas import ChatRequest, ChatResponse
from llm import ask_llm
app = FastAPI()

@app.get("/")
def home():
    return {"message": "أهلاً، السيرفر شغال!"}

@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    reply = ask_llm(request.message)
    return ChatResponse(reply=reply)

from config import LLM_PROVIDER
print("==========================================")
print("CURRENT PROVIDER IS:", LLM_PROVIDER)
print("==========================================")