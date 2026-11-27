
from fastapi import FastAPI

app = FastAPI(
    title="Claim Verifier",
    description="AI-powered multi-agent claim verification system",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message": "Claim Verifier API is running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
