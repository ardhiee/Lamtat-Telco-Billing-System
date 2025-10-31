from pydantic import BaseModel, Field
from typing import Optional, List

class Account(BaseModel):
    id: str
    name: str
    plan: str
    balance: float = 0.0

class Product(BaseModel):
    code: str
    description: str
    price: float

class MediationRecord(BaseModel):
    account_id: str
    units: int
    event_type: str  # voice|sms|data

class RatingRequest(BaseModel):
    account_id: str
    units: int
    event_type: str

class BillRunRequest(BaseModel):
    cycle: str  # e.g. 2025-10
    dry_run: bool = True

class Payment(BaseModel):
    account_id: str
    amount: float
    method: str = "card"

class Adjustment(BaseModel):
    account_id: str
    type: str  # credit/debit
    amount: float
    reason: Optional[str] = None

class Dunning(BaseModel):
    account_id: str
    step: str  # letter1, letter2, suspend