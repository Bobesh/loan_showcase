# services/scoring/main_service.py

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ScoreRequest(BaseModel):
    application: dict

@app.post("/score")
async def score(req: ScoreRequest):
    # placeholder: in real life compute model / rules
    return {"status": "ok", "score": 123}
