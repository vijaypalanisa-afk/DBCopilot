from fastapi import FastAPI
from routers import inventory
from routers import chat

app = FastAPI(
    title       = "DBCopilot API",
    description = "Intelligent Database Control Plane",
    version     = "1.0.0"
)

# Register routers
app.include_router(inventory.router)
app.include_router(chat.router)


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
        "docs":    "Visit /docs for API documentation"
    }

