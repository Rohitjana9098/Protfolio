
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.chat import chat

# 1. Initialize FastAPI
app = FastAPI(
    title="Rohit Jana AI Portfolio API",
    description="RAG-powered AI Portfolio Assistant",
    version="1.0.0"
)

# 2. Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict this to your frontend domain later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Define request structure
class ChatRequest(BaseModel):
    question: str

# 4. Define response structure
class ChatResponse(BaseModel):
    answer: str

# 5. Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Rohit Jana's AI Portfolio API"
    }

# 6. Chat endpoint
@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):

    answer = chat(request.question)

    return ChatResponse(answer=answer)
