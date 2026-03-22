# =============================================
# DBCopilot FastAPI Main Application
# =============================================

from fastapi import FastAPI
from routers import inventory

# Create FastAPI app
app = FastAPI(
    title       = "DBCopilot API",
    description = "Intelligent Database Control Plane",
    version     = "1.0.0"
)

# Register routers
app.include_router(inventory.router)


# Health check endpoint
@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status":  "alive",
        "service": "DBCopilot API",
        "version": "1.0.0"
    }


# Root endpoint
@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Welcome to DBCopilot API",
        "docs":    "Visit /docs for API documentation"
    }
