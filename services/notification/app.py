# services/notification/main_service.py
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class NotifyReq(BaseModel):
    application_id: str
    reason: str

@app.post("/notify_rejected")
async def notify_rejected(req: NotifyReq):
    # demo: print - in real main_service send SMTP or external service
    print(f"[NOTIFY] Application {req.application_id} rejected: {req.reason}")
    return {"status": "sent"}
