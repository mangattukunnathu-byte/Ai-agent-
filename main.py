from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import agent_reply

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    user_input: str

@app.get("/")
def root():
    return {"message": "Mini Gemini AI Agent (offline) running 🚀"}

@app.post("/chat/")
def chat(req: ChatRequest):
    return {"reply": agent_reply(req.user_input)}
