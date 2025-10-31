from fastapi import APIRouter, HTTPException
from ..models import Account
from ..store import DB

router = APIRouter()

@router.post("", response_model=Account)
def create(a: Account):
    if a.id in DB["accounts"]:
        raise HTTPException(400, "Account exists")
    DB["accounts"][a.id] = a.model_dump()
    return a

@router.get("/{account_id}", response_model=Account)
def get(account_id: str):
    acc = DB["accounts"].get(account_id)
    if not acc:
        raise HTTPException(404, "Not found")
    return acc