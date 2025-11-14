# services/income_enrichment/main_service.py
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class EnrichRequest(BaseModel):
    email: str

@app.post("/enrich")
async def enrich(req: EnrichRequest):
    # demo incomes by year
    data = {
        "2020_EUR": 21000,
        "2021_EUR": 21000,
        "2022_EUR": 22000
    }
    return data
