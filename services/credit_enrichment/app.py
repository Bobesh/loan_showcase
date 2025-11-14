# services/credit_enrichment/main_service.py
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class EnrichRequest(BaseModel):
    email: str
    first_name: str | None = None
    last_name: str | None = None

@app.post("/enrich")
async def enrich(req: EnrichRequest):
    # simple deterministic-ish demo value
    credit = 50 + (abs(hash(req.email)) % 200)
    return {"credit": credit}
