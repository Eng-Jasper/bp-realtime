from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

class Reading(BaseModel):
    timestamp: datetime
    sys: float
    dia: float
    pulse: float | None = None
    note: str | None = ""

@app.post("/ingest")
def ingest(reading: Reading):
    # For now, just confirm reception
    return {
        "should_notify": False,
        "subject": "BP received",
        "message": f"Received {reading.sys}/{reading.dia}"
    }

@app.get("/")
def root():
    return {"status": "BP system running"}
