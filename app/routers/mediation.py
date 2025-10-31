from fastapi import APIRouter, HTTPException
from ..models import MediationRecord
from ..store import DB

router = APIRouter()

@router.post("/ingest")
def ingest(rec: MediationRecord):
    if rec.account_id not in DB["accounts"]:
        raise HTTPException(404, "Account missing")
    DB["mediation"].append(rec.model_dump())
    return {"status": "accepted"}