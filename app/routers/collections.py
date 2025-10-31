from fastapi import APIRouter
from ..models import Dunning
from ..store import DB

router = APIRouter()

@router.post("/dunning")
def dunning(d: Dunning):
    DB["dunning"].append(d.model_dump())
    return {"status": "queued"}

@router.get("/balance/{account_id}")
def balance(account_id: str):
    return {"account_id": account_id, "balance": DB["accounts"].get(account_id, {}).get("balance", 0.0)}