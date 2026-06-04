from fastapi import APIRouter
from pydantic import BaseModel
router = APIRouter()

class TokenVerifyRequest(BaseModel):
    id_token: str

@router.post("/verify")
async def verify_token(body: TokenVerifyRequest):
    return {"status": "ok", "uid": None}
