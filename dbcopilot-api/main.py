from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from routers import inventory, chat

app = FastAPI(
    title       = "DBCopilot API",
    description = "Intelligent Database Control Plane",
    version     = "1.0.0"
)

app.include_router(inventory.router)
app.include_router(chat.router)

# Serve frontend
app.mount("/static",
    StaticFiles(directory="/ansible/dbcopilot-api/frontend"),
    name="static")

@app.get("/ui")
def serve_ui():
    return FileResponse(
        "/ansible/dbcopilot-api/frontend/index.html"
    )

@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status":  "alive",
        "service": "DBCopilot API",
        "version": "1.0.0"
    }

@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Welcome to DBCopilot API",
        "docs":    "Visit /docs for API documentation",
        "ui":      "Visit /ui for chatbot interface"
    }
