from fastapi import FastAPI
from .routers import accounts, catalog, mediation, rating, billrun, payments, adjustments, collections, reports

app = FastAPI(title="TBS Backend (Sample)", version="0.1.0")

app.include_router(accounts.router, prefix="/accounts", tags=["Customer Account"])
app.include_router(catalog.router, prefix="/catalog", tags=["Product & Pricing"])
app.include_router(mediation.router, prefix="/mediation", tags=["Usage Mediation"])
app.include_router(rating.router, prefix="/rating", tags=["Rating & Charging"])
app.include_router(billrun.router, prefix="/billrun", tags=["Bill Cycle & Invoicing"])
app.include_router(payments.router, prefix="/payments", tags=["Payments & Refunds"])
app.include_router(adjustments.router, prefix="/adjustments", tags=["Adjustments & Disputes"])
app.include_router(collections.router, prefix="/collections", tags=["Collections"])
app.include_router(reports.router, prefix="/reports", tags=["Reporting & Analytics"])

@app.get("/", tags=["Health"])
def health():
    return {"status": "ok", "service": "TBS Backend (Sample)"}