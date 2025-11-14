# services/customer_enrichment/main_service.py
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class EnrichRequest(BaseModel):
    email: str

@app.post("/enrich")
async def enrich(req: EnrichRequest):
    # for showcase we return deterministic False
    return {"former_prisoner": False}
