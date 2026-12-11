from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from backend.database import initialize_database, get_connection
from backend.chatbot import generate_response
from backend.memory import (
    get_memories, save_memory, delete_memory, get_chat_history,
    get_user_sessions, delete_chat_session
)
from backend.summarizer import summarize_conversation
from backend.schemas import ChatRequest, ChatResponse, MemoryRequest

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield

app = FastAPI(
    title="AI Chatbot with Memory",
    description="Chatbot with short-term history, long-term memory, and summaries.",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/")
def home():
    return {"status": "success", "message": "AI Chatbot API is running"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        answer = generate_response(request.user_id, request.session_id, request.question)
        return ChatResponse(
            user_id=request.user_id, session_id=request.session_id,
            question=request.question, answer=answer
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@app.post("/memories")
def create_memory(request: MemoryRequest):
    save_memory(request.user_id, request.memory_key, request.memory_value)
    return {"message": "Memory saved", "user_id": request.user_id}

@app.get("/memories/{user_id}")
def view_memories(user_id: str):
    return {"user_id": user_id, "memories": get_memories(user_id)}

@app.delete("/memories/{user_id}/{memory_key}")
def remove_memory(user_id: str, memory_key: str):
    if not delete_memory(user_id, memory_key):
        raise HTTPException(status_code=404, detail="Memory not found")
    return {"message": "Memory deleted"}

@app.get("/history/{user_id}/{session_id}")
def history(user_id: str, session_id: str):
    rows = get_chat_history(user_id, session_id, limit=100)
    return {"messages": [dict(row) for row in rows]}

@app.get("/sessions/{user_id}")
def sessions(user_id: str):
    return {"sessions": get_user_sessions(user_id)}

@app.delete("/sessions/{user_id}/{session_id}")
def remove_session(user_id: str, session_id: str):
    if not delete_chat_session(user_id, session_id):
        raise HTTPException(status_code=404, detail="Session not found")
    return {"message": "Session and its summary deleted"}

@app.post("/summaries/{user_id}/{session_id}")
def create_summary(user_id: str, session_id: str):
    try:
        summary = summarize_conversation(user_id, session_id)
        return {"user_id": user_id, "session_id": session_id, "summary": summary}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@app.get("/summaries/{user_id}/{session_id}")
def view_summary(user_id: str, session_id: str):
    from backend.memory import get_conversation_summary
    summary = get_conversation_summary(user_id, session_id)
    if summary is None:
        raise HTTPException(status_code=404, detail="Summary not found")
    return {"summary": summary}
