from fastapi import FastAPI, Request
from src.utils.log_sink import send_log

app = FastAPI()

@app.post("/ingest")
async def ingest_event(req: Request):
    data = await req.json()
    send_log(data)
    return {"status": "logged"}
