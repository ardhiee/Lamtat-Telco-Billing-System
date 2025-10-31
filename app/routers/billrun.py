from fastapi import APIRouter
from ..models import BillRunRequest
from ..store import DB

router = APIRouter()

@router.post("/run")
def run(req: BillRunRequest):
    total_accounts = len(DB["accounts"])
    total_charges = sum(c["amount"] for c in DB["charges"])
    invoice = {"cycle": req.cycle, "total_accounts": total_accounts, "total_charges": total_charges, "dry_run": req.dry_run}
    DB["invoices"].append(invoice)
    return invoice