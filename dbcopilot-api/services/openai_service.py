# =============================================
# DBCopilot — Groq AI Service
# Converts DB data to human readable answers
# =============================================

from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL

client = Groq(api_key=GROQ_API_KEY)


def ask_dbcopilot(question: str, db_data: dict) -> str:
    """
    Send question + DB inventory data to Groq
    Returns human readable answer
    """

    # Build system prompt
    system_prompt = """You are DBCopilot — an intelligent 
database fleet assistant. You help DBAs manage and 
understand their PostgreSQL and MariaDB database fleet.

You have access to real-time inventory data from the 
database fleet. Answer questions clearly and concisely 
in plain English. Always be specific with server names, 
versions, and counts when available.

For any action requests (patching, restarting):
- Tier-1 servers: always refuse and suggest CAB request
- Tier-2 servers: ask for approval confirmation
- Tier-3 servers: confirm before proceeding

Keep answers short and to the point."""

    # Build user message with DB context
    user_message = f"""
Current database fleet inventory:
{db_data}

DBA Question: {question}

Please answer based on the inventory data above.
"""

    # Call Groq API
    response = client.chat.completions.create(
        model    = GROQ_MODEL,
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_message}
        ],
        max_tokens  = 500,
        temperature = 0.1
    )

    return response.choices[0].message.content
