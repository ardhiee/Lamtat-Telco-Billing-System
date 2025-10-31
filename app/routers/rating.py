from fastapi import APIRouter, HTTPException
from ..models import RatingRequest
from ..store import DB

router = APIRouter()

RATES = {"voice": 0.1, "sms": 0.05, "data": 0.01}

@router.post("/charge")
def charge(req: RatingRequest):
    if req.account_id not in DB["accounts"]:
        raise HTTPException(404, "Account missing")
    rate = RATES.get(req.event_type, 0.0)
    amount = round(req.units * rate, 2)
    charge = {"account_id": req.account_id, "amount": amount, "event_type": req.event_type, "units": req.units}
    DB["charges"].append(charge)
    DB["accounts"][req.account_id]["balance"] += amount
    return charge