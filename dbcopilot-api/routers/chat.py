# =============================================
# DBCopilot — Chat Router
# Natural language interface for DB fleet
# =============================================

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.db_service import (
    get_inventory_summary,
    get_all_servers,
    get_last_discovery
)
from services.openai_service import ask_dbcopilot

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    question: str
    answer:   str
    status:   str


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Ask a natural language question about your DB fleet"""

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        # Step 1: Fetch current inventory data
        summary       = get_inventory_summary()
        servers       = get_all_servers()
        last_sync     = get_last_discovery()

        # Step 2: Build DB context for AI
        db_data = {
            "summary":       summary,
            "servers":       servers,
            "last_sync":     str(last_sync)
        }

        # Step 3: Ask Groq AI
        answer = ask_dbcopilot(request.question, db_data)

        return ChatResponse(
            question = request.question,
            answer   = answer,
            status   = "success"
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat error: {str(e)}"
        )
