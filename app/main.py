
from fastapi import FastAPI

from app.api.routes import router


app = FastAPI(
    title="Claim Verifier",
    description="AI-powered multi-agent claim verification system",
    version="0.1.0"
)


app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Claim Verifier API is running"
    }
