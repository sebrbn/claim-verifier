
from pydantic import BaseModel, Field
from typing import Literal


class ClaimRequest(BaseModel):
    claim: str = Field(
        min_length=10,
        max_length=2000,
        description="The factual claim to verify"
    )


class ClaimResponse(BaseModel):
    claim: str
    status: Literal["processing"]
    message: str
