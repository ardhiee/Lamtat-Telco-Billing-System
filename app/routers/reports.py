from fastapi import APIRouter
from ..store import DB

router = APIRouter()

@router.get("/kpis")
def kpis():
    return {
        "accounts": len(DB["accounts"]),
        "products": len(DB["products"]),
        "charges": len(DB["charges"]),
        "payments": len(DB["payments"]),
        "invoices": len(DB["invoices"]),
    }