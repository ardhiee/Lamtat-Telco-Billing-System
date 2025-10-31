from fastapi import APIRouter
from ..models import Product
from ..store import DB

router = APIRouter()

@router.post("/products")
def upsert(p: Product):
    DB["products"][p.code] = p.model_dump()
    return {"status": "ok", **p.model_dump()}

@router.get("/products")
def list_products():
    return list(DB["products"].values())