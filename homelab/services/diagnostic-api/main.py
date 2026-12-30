import asyncio
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse

app = FastAPI(title="NetLab Diagnostic API", version="0.1.0")


@app.get("/")
def root():
    return {"service": "NetLab Diagnostic API", "status": "running"}


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/delay")
async def delay(seconds: float = Query(default=2, ge=0, le=30)):
    await asyncio.sleep(seconds)
    return {"status": "completed", "delay_seconds": seconds}


@app.get("/status/{code}")
def status_code(code: int):
    if not 400 <= code <= 599:
        raise HTTPException(status_code=400, detail="Use a status code from 400 to 599")

    return JSONResponse(
        status_code=code,
        content={"status": "intentional_error", "code": code}
    )
