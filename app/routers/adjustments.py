from fastapi import APIRouter, HTTPException
from ..models import Adjustment
from ..store import DB

router = APIRouter()

@router.post("")
def create(adj: Adjustment):
    if adj.account_id not in DB["accounts"]:
        raise HTTPException(404, "Account missing")
    delta = adj.amount if adj.type == "debit" else -adj.amount
    DB["accounts"][adj.account_id]["balance"] += delta
    DB["adjustments"].append(adj.model_dump())
    return {"status": "ok"}