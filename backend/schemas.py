from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    user_id: str = Field(min_length=1, max_length=100)
    session_id: str = Field(min_length=1, max_length=100)
    question: str = Field(min_length=1)

class ChatResponse(BaseModel):
    user_id: str
    session_id: str
    question: str
    answer: str

class MemoryRequest(BaseModel):
    user_id: str = Field(min_length=1, max_length=100)
    memory_key: str = Field(min_length=1, max_length=100)
    memory_value: str = Field(min_length=1)
