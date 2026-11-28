
from fastapi import APIRouter

from app.schemas.claim import ClaimRequest, ClaimResponse
from app.services.verification import process_claim


router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@router.post(
    "/verify",
    response_model=ClaimResponse
)
def verify_claim(request: ClaimRequest):

    result = process_claim(request.claim)

    return result
