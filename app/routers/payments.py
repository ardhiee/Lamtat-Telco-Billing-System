from fastapi import APIRouter, HTTPException
from ..models import Payment
from ..store import DB

router = APIRouter()

@router.post("/capture")
def capture(p: Payment):
    if p.account_id not in DB["accounts"]:
        raise HTTPException(404, "Account missing")
    DB["accounts"][p.account_id]["balance"] -= p.amount
    DB["payments"].append(p.model_dump())
    return {"status": "captured"}